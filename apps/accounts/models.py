from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class PatientProfile(models.Model):
    """Demographics owned by one signed-in account."""

    SEX_CHOICES = [
        ("", "Not specified"),
        ("female", "Female"),
        ("male", "Male"),
        ("other", "Other"),
        ("prefer_not_to_say", "Prefer not to say"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="patient_profile",
    )
    phone = models.CharField(max_length=32, blank=True)
    sex = models.CharField(max_length=24, choices=SEX_CHOICES, blank=True, default="")
    age = models.PositiveSmallIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(130)],
    )
    location = models.CharField(max_length=255, blank=True)
    # Optional profile photo shown on the profile page (uploaded via the
    # avatar form in apps/accounts/views.py). Storage follows the project's
    # STORAGES["default"] backend (local disk in dev, Cloudinary in prod).
    avatar = models.ImageField(
        upload_to="avatars/",
        blank=True,
        null=True,
        help_text="Optional profile photo (JPG, PNG or WebP).",
    )

    def __str__(self):
        return f"Patient profile for {self.user.get_username()}"


class PasswordResetOTP(models.Model):
    """One single-use 6-digit code e-mailed during "Forgot password".

    Security properties (see apps/accounts/otp.py):
    - only a keyed HMAC of the code is stored (``code_hash``), never the
      code itself, so a database leak cannot reveal valid codes;
    - the code expires ``PASSWORD_RESET_OTP_TTL_SECONDS`` (default 5 min)
      after creation and can be used exactly once (``used_at``);
    - ``attempts`` counts wrong entries so brute-force can be throttled;
    - ``request_ip`` is stored for audit purposes only.
    """

    email = models.EmailField(db_index=True)
    code_hash = models.CharField(max_length=64)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    used_at = models.DateTimeField(null=True, blank=True)
    attempts = models.PositiveSmallIntegerField(default=0)
    request_ip = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Password reset OTP"
        verbose_name_plural = "Password reset OTPs"
        indexes = [models.Index(fields=["email", "-created_at"])]

    def is_usable(self):
        """True while the code is unused, unexpired and not exhausted."""
        return (
            self.used_at is None
            and timezone.now() < self.expires_at
            and self.attempts < settings.PASSWORD_RESET_OTP_MAX_ATTEMPTS
        )

    def __str__(self):
        state = "used" if self.used_at else "open"
        return f"OTP for {self.email} ({state}, created {self.created_at:%Y-%m-%d %H:%M})"
