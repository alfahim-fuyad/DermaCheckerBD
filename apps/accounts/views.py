"""User account views: signup, login (use Django's built-in), profile,
dashboard, and the Forgot Password flow (6-digit e-mail OTP)."""
from collections import Counter
from datetime import timedelta

from django import forms
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import (
    AuthenticationForm,
    SetPasswordForm,
    UserCreationForm,
    UsernameField,
)
from django.core import signing
from django.core.validators import RegexValidator
from django.db.models import Count
from django.shortcuts import redirect, render
from django.utils import timezone
from django.views.decorators.cache import never_cache
from django.views.decorators.debug import sensitive_post_parameters
from django.views.decorators.http import require_http_methods
from django_ratelimit.decorators import ratelimit
from PIL import Image

from apps.common.services.prediction import PredictionService
from apps.accounts import otp as otp_service
from apps.accounts.models import PatientProfile, PasswordResetOTP
from apps.predictor.models import PredictionRecord
from apps.tracker.models import LesionRecord


class SignupForm(UserCreationForm):
    """Built-in Django user creation form, no custom fields."""

    class Meta(UserCreationForm.Meta):
        fields = ("username",)


class EmailOrUsernameAuthenticationForm(AuthenticationForm):
    """Login form whose first field accepts a username OR the account e-mail.

    The credential lookup happens in EmailOrUsernameModelBackend
    (apps/accounts/backends.py); this form only relabels the field and adds
    Bootstrap styling. Everything else (password checks, inactive-user
    rejection, staff-account confirmation) is Django's built-in behaviour.
    """

    username = UsernameField(
        label="Username or email",
        max_length=254,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "autofocus": True,
            "autocomplete": "username",
            "placeholder": "your-username or you@example.com",
            "data-i18n-ph": "auth.identifier_ph",
        }),
    )

    error_messages = {
        **AuthenticationForm.error_messages,
        "invalid_login": (
            "Please enter a correct username or email address and password. "
            "Note that both fields may be case-sensitive."
        ),
    }

    def __init__(self, request=None, *args, **kwargs):
        super().__init__(request=request, *args, **kwargs)
        password_field = self.fields["password"]
        password_field.widget.attrs.setdefault("class", "form-control")
        password_field.widget.attrs.setdefault("autocomplete", "current-password")
        password_field.widget.attrs.setdefault("placeholder", "Your password")
        password_field.widget.attrs.setdefault("data-i18n-ph", "auth.password_ph")


class AvatarForm(forms.ModelForm):
    """Upload or replace the account's profile photo (optional)."""

    class Meta:
        model = PatientProfile
        fields = ("avatar",)

    def clean_avatar(self):
        """Validate type, size and dimensions of the uploaded profile photo."""
        avatar = self.cleaned_data.get("avatar")
        if not avatar:
            return avatar
        if avatar.size and avatar.size > settings.PROFILE_AVATAR_MAX_BYTES:
            raise forms.ValidationError(
                "That image is too large. Please upload a photo of 5 MB or "
                "less."
            )
        try:
            with Image.open(avatar) as image:
                image.verify()  # rejects corrupt or non-image content
        except Exception:
            raise forms.ValidationError(
                "That file doesn't look like a valid image. Please upload a "
                "JPG, PNG or WebP photo."
            )
        avatar.seek(0)
        try:
            with Image.open(avatar) as image:
                width, height = image.size
        except Exception:
            raise forms.ValidationError(
                "The image could not be read. Please try another photo."
            )
        if width < 64 or height < 64:
            raise forms.ValidationError(
                "The image is too small. Please upload a photo of at least "
                "64\u00d764 pixels."
            )
        if width > 4096 or height > 4096:
            raise forms.ValidationError(
                "The image is too large. Please upload a photo of at most "
                "4096\u00d74096 pixels."
            )
        return avatar


def _delete_stored_avatar(name):
    """Best-effort delete of a stored avatar file (never blocks the flow)."""
    if not name:
        return
    try:
        PatientProfile._meta.get_field("avatar").storage.delete(name)
    except Exception:
        # A stale file on the storage backend must not break the profile
        # page; it can be cleaned up by the operator later.
        pass


class ProfileForm(forms.ModelForm):
    """Edit the account's display name and email address."""

    name = forms.CharField(
        max_length=150,
        required=False,
        label="Name",
        widget=forms.TextInput(attrs={"class": "form-control", "autocomplete": "name"}),
    )

    class Meta:
        model = get_user_model()
        fields = ("email",)
        widgets = {
            "email": forms.EmailInput(
                attrs={"class": "form-control", "autocomplete": "email"}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance:
            self.initial.setdefault(
                "name",
                " ".join(part for part in (
                    self.instance.first_name, self.instance.last_name
                ) if part),
            )

    def save(self, commit=True):
        user = super().save(commit=False)
        name_parts = self.cleaned_data["name"].strip().split(maxsplit=1)
        user.first_name = name_parts[0] if name_parts else ""
        user.last_name = name_parts[1] if len(name_parts) > 1 else ""
        if commit:
            user.save()
        return user


class ForgotPasswordForm(forms.Form):
    """Step 1 of the password reset: just the account e-mail."""

    email = forms.EmailField(
        label="Email address",
        max_length=254,
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "autocomplete": "email",
            "autofocus": True,
            "placeholder": "you@example.com",
        }),
    )


class OTPForm(forms.Form):
    """Step 2 of the password reset: the 6-digit code from the e-mail."""

    code = forms.CharField(
        label="6-digit code",
        min_length=6,
        max_length=6,
        validators=[RegexValidator(
            r"^\d{6}$",
            "Enter the 6-digit code from the e-mail.",
        )],
        widget=forms.TextInput(attrs={
            "class": "form-control otp-input",
            "inputmode": "numeric",
            "autocomplete": "one-time-code",
            "autofocus": True,
            "maxlength": 6,
            "pattern": "[0-9]*",
            "aria-describedby": "otp-help",
        }),
    )


class PatientProfileForm(forms.ModelForm):
    """Patient contact and demographic details."""

    class Meta:
        model = PatientProfile
        fields = ("phone", "sex", "age", "location")
        widgets = {
            "phone": forms.TextInput(attrs={
                "class": "form-control", "autocomplete": "tel", "type": "tel",
            }),
            "sex": forms.Select(attrs={"class": "form-select"}),
            "age": forms.NumberInput(attrs={
                "class": "form-control", "min": 0, "max": 130,
            }),
            "location": forms.TextInput(attrs={
                "class": "form-control", "autocomplete": "address-level2",
            }),
        }


@require_http_methods(["GET", "POST"])
def signup_view(request):
    if request.user.is_authenticated:
        return redirect("core:home")
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Multiple auth backends are configured (Django's ModelBackend +
            # allauth's for Google Sign-In), so login() needs the explicit
            # backend for this locally-created account.
            login(request, user, backend="django.contrib.auth.backends.ModelBackend")
            return redirect("core:home")
    else:
        form = SignupForm()
    return render(request, "registration/signup.html", {"form": form})


@login_required
@require_http_methods(["GET", "POST"])
def profile_view(request):
    user = request.user
    patient_profile, _ = PatientProfile.objects.get_or_create(user=user)
    avatar_form = AvatarForm(instance=patient_profile)
    if request.method == "POST":
        if "save_avatar" in request.POST:
            # Profile-photo upload/replace; the details forms stay unbound.
            # NOTE: the previous file name must be read from the database
            # before the bound form runs — a bound ModelForm assigns the
            # uploaded file onto the instance during validation, which would
            # otherwise clobber the old name (and lose the "avatars/" prefix).
            previous_name = (
                PatientProfile.objects.filter(pk=patient_profile.pk)
                .values_list("avatar", flat=True)
                .first()
            )
            avatar_form = AvatarForm(
                request.POST, request.FILES, instance=patient_profile
            )
            if avatar_form.is_valid():
                avatar_form.save()
                if previous_name and previous_name != patient_profile.avatar.name:
                    _delete_stored_avatar(previous_name)
                messages.success(request, "Your profile photo has been updated.")
                return redirect("account_profile")
            form = ProfileForm(instance=user)
            details_form = PatientProfileForm(instance=patient_profile)
        elif "remove_avatar" in request.POST:
            _delete_stored_avatar(patient_profile.avatar.name)
            patient_profile.avatar = None
            patient_profile.save(update_fields=["avatar"])
            messages.success(request, "Your profile photo has been removed.")
            return redirect("account_profile")
        else:
            form = ProfileForm(request.POST, instance=user)
            details_form = PatientProfileForm(request.POST, instance=patient_profile)
            if form.is_valid() and details_form.is_valid():
                form.save()
                details_form.save()
                messages.success(request, "Your profile has been updated.")
                return redirect("account_profile")
    else:
        form = ProfileForm(instance=user)
        details_form = PatientProfileForm(instance=patient_profile)

    display_name = " ".join(
        part for part in (user.first_name, user.last_name) if part
    ) or user.get_username()
    initials = "".join(
        word[:1] for word in display_name.split()[:2]
    ).upper() or "U"
    ctx = {
        "user": user,
        "form": form,
        "patient_profile": patient_profile,
        "details_form": details_form,
        "avatar_form": avatar_form,
        "display_name": display_name,
        "avatar_initials": initials,
        "avatar_max_bytes": settings.PROFILE_AVATAR_MAX_BYTES,
        "avatar_max_mb": settings.PROFILE_AVATAR_MAX_BYTES // (1024 * 1024),
        "predictions_count": PredictionRecord.objects.filter(user=user).count(),
        "tracked_lesions": LesionRecord.objects.filter(user=user).count(),
        "recent_predictions": PredictionRecord.objects.filter(user=user).order_by("-created_at")[:5],
    }
    return render(request, "registration/profile.html", ctx)


@login_required
def dashboard_view(request):
    """Real-data dashboard for an authenticated user.

    Aggregates:
      - Total predictions
      - Saved images (alias of total predictions; one image per record)
      - Tracked lesions
      - Reports available (also total predictions; each has a PDF)
      - 7-day activity sparkline
      - Per-class prediction distribution (for the chart)
      - Top category (benign / malignant / pre malignant)
      - Recent activity feed (predictions + tracker updates merged)
    """
    user = request.user
    predictions_qs = PredictionRecord.objects.filter(user=user)
    tracker_qs = LesionRecord.objects.filter(user=user)

    total_predictions = predictions_qs.count()
    total_tracker = tracker_qs.count()
    reports_available = total_predictions  # each prediction has a PDF

    # 7-day activity
    today = timezone.now().date()
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    daily_counts = []
    for d in days:
        next_day = d + timedelta(days=1)
        c = predictions_qs.filter(
            created_at__date__gte=d, created_at__date__lt=next_day
        ).count()
        daily_counts.append({"date": d.isoformat(), "count": c})

    # Per-class distribution
    class_dist_qs = (
        predictions_qs
        .values("predicted_class")
        .annotate(n=Count("id"))
        .order_by("-n")
    )
    counts_by_class = {row["predicted_class"]: row["n"] for row in class_dist_qs}
    class_distribution = [
        {
            "code": meta["code"],
            "name": meta["name"],
            "category": meta["category"],
            "count": counts_by_class.get(meta["code"], 0),
        }
        for meta in PredictionService.class_metadata()
    ]

    # Category totals
    category_counts = Counter(
        {item["category"]: 0 for item in PredictionService.class_metadata()}
    )
    for r in predictions_qs:
        category_counts[r.category] += 1
    # normalise keys for display
    category_distribution = [
        {"category": cat, "count": n}
        for cat, n in sorted(category_counts.items())
    ]

    # Recent activity (last 5 of each, merged)
    recent_preds = list(
        predictions_qs.order_by("-created_at")[:5].values(
            "reference_id", "predicted_class", "predicted_name",
            "image_name", "created_at"
        )
    )
    recent_lesions = list(
        tracker_qs.order_by("-updated_at")[:5].values(
            "lesion_id", "label", "updated_at"
        )
    )
    activity_feed = []
    for p in recent_preds:
        activity_feed.append({
            "type": "prediction",
            "code": p["predicted_class"],
            "label": p["predicted_name"],
            "image_name": p["image_name"] or p["predicted_name"],
            "when": p["created_at"],
            "url_name": "predictor:result",
            "url_arg": p["reference_id"],
            "icon": "scan-search",
        })
    for t in recent_lesions:
        activity_feed.append({
            "type": "tracker",
            "label": t["label"],
            "when": t["updated_at"],
            "url_name": "tracker:detail",
            "url_arg": t["lesion_id"],
            "icon": "calendar-clock",
        })
    activity_feed.sort(key=lambda x: x["when"], reverse=True)
    activity_feed = activity_feed[:8]

    # Quick-action shortcuts
    quick_actions = [
        {"label": "New Prediction", "icon": "scan-search",
         "url_name": "predictor:upload", "kind": "primary"},
        {"label": "Find a Doctor", "icon": "map-pin",
         "url_name": "doctors:finder", "kind": "outline"},
        {"label": "Compare Images", "icon": "layers",
         "url_name": "multi_image:compare", "kind": "outline"},
        {"label": "View History", "icon": "history",
         "url_name": "predictor:history", "kind": "outline"},
        {"label": "Reliability Check", "icon": "activity",
         "url_name": "reliability:check", "kind": "outline"},
        {"label": "Tracker", "icon": "calendar-clock",
         "url_name": "tracker:index", "kind": "outline"},
        {"label": "Skin Health Library", "icon": "book-open",
         "url_name": "education:index", "kind": "outline"},
        {"label": "Warning Signs", "icon": "alert-triangle",
         "url_name": "questionnaire:form", "kind": "outline"},
    ]

    ctx = {
        "user": user,
        "stats": {
            "total_predictions": total_predictions,
            "saved_images": total_predictions,
            "tracked_lesions": total_tracker,
            "reports_available": reports_available,
        },
        "daily_counts": daily_counts,
        "class_distribution": class_distribution,
        "category_distribution": category_distribution,
        "activity_feed": activity_feed,
        "quick_actions": quick_actions,
    }
    return render(request, "registration/dashboard.html", ctx)


# ---------------------------------------------------------------------------
# Forgot Password (6-digit e-mail OTP)
#
# Three steps carried by a signed session token (django.core.signing):
#   1. forgot_password — submit the e-mail, a code is sent (5 min, single use)
#   2. verify_otp      — enter the code (+ resend button, 60 s cooldown)
#   3. reset_password  — set the new password (only after a verified code)
#
# Every response is identical whether or not the e-mail belongs to an
# account, so the flow cannot reveal registered addresses. The OTP details
# live in apps/accounts/otp.py and the PasswordResetOTP model.
# ---------------------------------------------------------------------------

_RESET_SALT = "derma.pwreset"          # domain-separated signer for reset tokens
_STAGE_REQUEST = "request"              # token stage: e-mail submitted, awaiting OTP
_STAGE_VERIFIED = "verified"            # token stage: OTP verified, may set password
_REQUEST_TOKEN_MAX_AGE = 1800           # 30 min to finish the whole request stage


def _make_reset_token(email, stage):
    """Signed, timestamped session value binding the flow to one e-mail."""
    return signing.TimestampSigner(salt=_RESET_SALT).sign_object(
        {"email": email, "stage": stage}
    )


def _read_reset_token(token, stage, max_age):
    """Return the e-mail inside *token* if valid for *stage*, else None."""
    try:
        data = signing.TimestampSigner(salt=_RESET_SALT).unsign_object(
            token, max_age=max_age
        )
    except (signing.BadSignature, signing.SignatureExpired):
        return None
    if not isinstance(data, dict) or data.get("stage") != stage:
        return None
    return str(data.get("email") or "")


def _pwreset_session_email(request, stage):
    token = request.session.get("pwreset_token")
    if not token:
        return None
    return _read_reset_token(token, stage, _REQUEST_TOKEN_MAX_AGE)


def _remaining_cooldown(email):
    """Seconds left before another code may be requested (0 = allowed)."""
    latest = (
        PasswordResetOTP.objects.filter(email__iexact=email)
        .order_by("-created_at")
        .first()
    )
    if latest is None:
        return 0
    elapsed = (timezone.now() - latest.created_at).total_seconds()
    return max(0, int(settings.PASSWORD_RESET_RESEND_COOLDOWN_SECONDS - elapsed) + 1)


def _is_ip_limited(request):
    """True when django-ratelimit flagged this request (block=False)."""
    return bool(getattr(request, "limited", False))


@never_cache
@ratelimit(key="ip", rate=settings.PASSWORD_RESET_IP_RATE_LIMIT, method="POST", block=False)
@require_http_methods(["GET", "POST"])
def forgot_password_view(request):
    """Step 1 — ask for the account e-mail and send a 6-digit OTP."""
    if request.user.is_authenticated:
        return redirect("core:home")
    if request.method == "POST":
        if _is_ip_limited(request):
            form = ForgotPasswordForm(request.POST)
            form.add_error(
                None, "Too many requests. Please wait a minute and try again."
            )
            return render(
                request,
                "registration/forgot_password.html",
                {"form": form},
                status=429,
            )
        form = ForgotPasswordForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"].strip()
            user = otp_service.find_user_by_email(email)
            if user is not None and (user.email or "").strip():
                ok, _wait, error_message = otp_service.issue_otp(user, request)
                if not ok:
                    form.add_error(None, error_message)
                    return render(
                        request,
                        "registration/forgot_password.html",
                        {"form": form},
                        status=429 if "Too many" in error_message else 200,
                    )
            # Identical response for unknown addresses — no enumeration.
            request.session["pwreset_token"] = _make_reset_token(
                email, _STAGE_REQUEST
            )
            messages.success(
                request,
                "If that e-mail address is registered, a 6-digit code has "
                "been sent. It expires in 5 minutes.",
            )
            return redirect("verify_otp")
    else:
        form = ForgotPasswordForm()
    return render(request, "registration/forgot_password.html", {"form": form})


@never_cache
@ratelimit(key="ip", rate=settings.PASSWORD_RESET_IP_RATE_LIMIT, method="POST", block=False)
@require_http_methods(["GET", "POST"])
def verify_otp_view(request):
    """Step 2 — enter the 6-digit code (5 min validity, single use)."""
    if request.user.is_authenticated:
        return redirect("core:home")
    email = _pwreset_session_email(request, _STAGE_REQUEST)
    if not email:
        messages.info(
            request,
            "Your password-reset session has expired. Please start again.",
        )
        return redirect("forgot_password")
    masked_email = otp_service.mask_email(email)
    if request.method == "POST":
        if _is_ip_limited(request):
            form = OTPForm()
            form.add_error(
                None, "Too many requests. Please wait a minute and try again."
            )
            return render(
                request,
                "registration/verify_otp.html",
                {"form": form, "masked_email": masked_email},
                status=429,
            )
        form = OTPForm(request.POST)
        if form.is_valid():
            result = otp_service.verify_otp(email, form.cleaned_data["code"])
            if result == otp_service.RESULT_OK:
                request.session["pwreset_token"] = _make_reset_token(
                    email, _STAGE_VERIFIED
                )
                messages.success(
                    request, "Code verified. Please choose a new password."
                )
                return redirect("reset_password")
            if result == otp_service.RESULT_LOCKED:
                form.add_error(
                    None,
                    "Too many incorrect attempts. Please request a new code "
                    "and try again.",
                )
            else:
                form.add_error(
                    None,
                    "That code is invalid or has expired. Please try again.",
                )
    else:
        form = OTPForm()
    return render(
        request,
        "registration/verify_otp.html",
        {
            "form": form,
            "masked_email": masked_email,
            "resend_wait": _remaining_cooldown(email),
        },
    )


@never_cache
@ratelimit(key="ip", rate=settings.PASSWORD_RESET_IP_RATE_LIMIT, method="POST", block=False)
@require_http_methods(["POST"])
def resend_otp_view(request):
    """Step 2b — send a fresh code (60 s cooldown, hourly cap still apply)."""
    if request.user.is_authenticated:
        return redirect("core:home")
    email = _pwreset_session_email(request, _STAGE_REQUEST)
    if not email:
        messages.info(
            request,
            "Your password-reset session has expired. Please start again.",
        )
        return redirect("forgot_password")
    if _is_ip_limited(request):
        messages.error(
            request, "Too many requests. Please wait a minute and try again."
        )
        return redirect("verify_otp")
    user = otp_service.find_user_by_email(email)
    if user is not None and (user.email or "").strip():
        ok, _wait, error_message = otp_service.issue_otp(user, request)
        if not ok:
            messages.error(request, error_message)
            return redirect("verify_otp")
    # Same response for unknown addresses — no enumeration.
    messages.success(
        request,
        "A new 6-digit code has been sent. It expires in 5 minutes.",
    )
    return redirect("verify_otp")


@never_cache
@sensitive_post_parameters()
@require_http_methods(["GET", "POST"])
def reset_password_view(request):
    """Step 3 — set the new password (reachable only after a verified OTP)."""
    if request.user.is_authenticated:
        return redirect("core:home")
    token = request.session.get("pwreset_token")
    email = (
        _read_reset_token(
            token, _STAGE_VERIFIED, settings.PASSWORD_RESET_VERIFIED_TTL_SECONDS
        )
        if token
        else None
    )
    if not email:
        messages.info(
            request,
            "Your password-reset session has expired. Please start again.",
        )
        return redirect("forgot_password")
    user = otp_service.find_user_by_email(email)
    if user is None:  # the account disappeared mid-flow
        request.session.pop("pwreset_token", None)
        return redirect("forgot_password")
    if request.method == "POST":
        form = SetPasswordForm(user, request.POST)
        if form.is_valid():
            form.save()
            otp_service.invalidate_all(email)
            otp_service.send_password_changed_notice(user)
            request.session.pop("pwreset_token", None)
            request.session.cycle_key()  # hygiene after an auth-state change
            messages.success(
                request,
                "Your password has been changed. Please sign in with the "
                "new password.",
            )
            return redirect("login")
    else:
        form = SetPasswordForm(user)
    return render(request, "registration/reset_password.html", {"form": form})
