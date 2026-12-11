"""Password-reset OTP service: issue, e-mail and verify 6-digit codes.

Security properties:

- Codes are generated with ``secrets`` (cryptographically secure) and only a
  keyed HMAC-SHA256 of the code is stored in ``PasswordResetOTP.code_hash`` —
  a database leak never reveals a usable code.
- A code expires after ``PASSWORD_RESET_OTP_TTL_SECONDS`` (default 5 minutes)
  and is single-use: verification marks it used and it can never match again.
- Brute force is throttled on three levels: at most
  ``PASSWORD_RESET_OTP_MAX_ATTEMPTS`` wrong entries per code, per-IP request
  rate limits in the views (django-ratelimit), and a
  ``PASSWORD_RESET_RESEND_COOLDOWN_SECONDS`` cooldown plus a
  ``PASSWORD_RESET_HOURLY_LIMIT`` cap on new codes per e-mail.
- Issuing a fresh code deletes the e-mail's previous unused codes, so only
  the newest code can ever verify.
- E-mail lookup responses stay identical whether or not an account exists,
  so the flow cannot be used to discover registered addresses.
"""
import hashlib
import hmac
import ipaddress
import logging
import secrets
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils import timezone

from apps.accounts.models import PasswordResetOTP

logger = logging.getLogger("apps.accounts")

# Verification results understood by the views.
RESULT_OK = "ok"            # code matched; caller may move to the reset step
RESULT_INVALID = "invalid"  # unknown, expired, superseded or already used
RESULT_LOCKED = "locked"    # too many wrong attempts for this code


def find_user_by_email(email):
    """Return the oldest account matching *email* (case-insensitive), or None."""
    User = get_user_model()
    email = (email or "").strip()
    if not email:
        return None
    return (
        User.objects.filter(email__iexact=email)
        .order_by("date_joined")
        .first()
    )


def generate_code():
    """Uniformly random 6-digit code as a zero-padded string ("000000"-"999999")."""
    return f"{secrets.randbelow(1_000_000):06d}"


def hash_code(email, code):
    """Keyed HMAC-SHA256 of the code; the key is derived from SECRET_KEY."""
    key = hashlib.sha256(("derma.otp:" + settings.SECRET_KEY).encode()).digest()
    message = f"{email.strip().lower()}:{code.strip()}".encode()
    return hmac.new(key, message, hashlib.sha256).hexdigest()


def mask_email(email):
    """"someone@gmail.com" -> "s***@gmail.com" (safe to show on a page)."""
    email = (email or "").strip()
    local, _, domain = email.partition("@")
    if not domain:
        return email
    shown = (local[:1] + "***") if local else "***"
    return f"{shown}@{domain}"


def client_ip(request):
    """Best-effort client address for rate limiting and audit logs.

    Behind Render's reverse proxy the real client address is the LAST entry
    of ``X-Forwarded-For`` (appended by the trusted proxy — everything before
    it can be spoofed by the client). Falls back to ``REMOTE_ADDR`` in local
    development. The value is strictly validated so django-ratelimit's
    ``RATELIMIT_IP_META_KEY`` can point at this function safely.
    """
    if request is None:
        return ""
    forwarded = request.META.get("HTTP_X_FORWARDED_FOR", "")
    if forwarded:
        candidate = forwarded.split(",")[-1].strip()
        try:
            return str(ipaddress.ip_address(candidate))
        except ValueError:
            pass  # malformed header — fall through to REMOTE_ADDR
    return request.META.get("REMOTE_ADDR", "") or ""


def issue_otp(user, request=None):
    """Create and e-mail a fresh OTP for *user*.

    Returns ``(ok, wait_seconds, error_message)``. When ``ok`` is False the
    caller shows ``error_message``; ``wait_seconds`` is the remaining resend
    cooldown (0 when not applicable).
    """
    email = (user.email or "").strip()
    now = timezone.now()

    # Housekeeping: drop stale rows so the table stays small and the
    # per-e-mail hourly count only reflects the recent past.
    PasswordResetOTP.objects.filter(
        email__iexact=email, created_at__lt=now - timedelta(days=1)
    ).delete()

    latest = (
        PasswordResetOTP.objects.filter(email__iexact=email)
        .order_by("-created_at")
        .first()
    )
    if latest is not None:
        elapsed = (now - latest.created_at).total_seconds()
        if elapsed < settings.PASSWORD_RESET_RESEND_COOLDOWN_SECONDS:
            wait = int(settings.PASSWORD_RESET_RESEND_COOLDOWN_SECONDS - elapsed) + 1
            noun = "second" if wait == 1 else "seconds"
            return (
                False,
                wait,
                f"Please wait {wait} more {noun} before requesting a new code.",
            )
        sent_last_hour = PasswordResetOTP.objects.filter(
            email__iexact=email, created_at__gte=now - timedelta(hours=1)
        ).count()
        if sent_last_hour >= settings.PASSWORD_RESET_HOURLY_LIMIT:
            return (
                False,
                0,
                "You've requested too many codes. Please try again in an hour.",
            )

    code = generate_code()
    otp = PasswordResetOTP.objects.create(
        email=email,
        code_hash=hash_code(email, code),
        expires_at=now + timedelta(seconds=settings.PASSWORD_RESET_OTP_TTL_SECONDS),
        request_ip=client_ip(request) or None,
    )
    # Only the newest code may ever work — drop any older unused ones.
    PasswordResetOTP.objects.filter(email__iexact=email, used_at__isnull=True).exclude(
        pk=otp.pk
    ).delete()

    try:
        _send_otp_email(user, email, code)
    except Exception:
        logger.exception(
            "Password-reset OTP e-mail could not be sent to %s", mask_email(email)
        )
        otp.delete()  # let the user retry immediately without hourly-limit penalty
        return (
            False,
            0,
            "We couldn't send the e-mail right now. Please try again in a moment.",
        )
    return True, 0, ""


def _send_otp_email(user, email, code):
    """Plain-text bilingual (EN + BN) OTP e-mail via the configured backend."""
    minutes = max(1, settings.PASSWORD_RESET_OTP_TTL_SECONDS // 60)
    body = render_to_string(
        "registration/emails/password_reset_otp.txt",
        {"code": code, "user": user, "minutes": minutes},
    )
    send_mail(
        subject=f"{code} is your DermaCheckerBD password-reset code",
        message=body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[email],
        fail_silently=False,
    )


def verify_otp(email, code):
    """Check *code* against the newest unused OTP for *email*.

    Returns ``RESULT_OK``, ``RESULT_INVALID`` or ``RESULT_LOCKED``. On a
    wrong entry the attempt counter is incremented; once it reaches
    ``PASSWORD_RESET_OTP_MAX_ATTEMPTS`` the code is deleted (locked) and can
    never be verified again.
    """
    email = (email or "").strip()
    code = (code or "").strip()
    otp = (
        PasswordResetOTP.objects.filter(email__iexact=email, used_at__isnull=True)
        .order_by("-created_at")
        .first()
    )
    if otp is None or timezone.now() >= otp.expires_at:
        return RESULT_INVALID
    if not hmac.compare_digest(otp.code_hash, hash_code(email, code)):
        otp.attempts += 1
        if otp.attempts >= settings.PASSWORD_RESET_OTP_MAX_ATTEMPTS:
            otp.delete()
            return RESULT_LOCKED
        otp.save(update_fields=["attempts"])
        return RESULT_INVALID
    otp.used_at = timezone.now()
    otp.save(update_fields=["used_at"])
    return RESULT_OK


def invalidate_all(email):
    """Delete every OTP for *email* (called after a successful reset)."""
    PasswordResetOTP.objects.filter(email__iexact=(email or "").strip()).delete()


def send_password_changed_notice(user):
    """Best-effort confirmation e-mail after the password was changed."""
    email = (user.email or "").strip()
    if not email:
        return
    try:
        body = render_to_string(
            "registration/emails/password_changed.txt", {"user": user}
        )
        send_mail(
            subject="Your DermaCheckerBD password was changed",
            message=body,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )
    except Exception:
        # The reset itself already succeeded; a failed notice must not
        # break the flow.
        logger.exception(
            "Password-changed notice could not be sent to %s", mask_email(email)
        )
