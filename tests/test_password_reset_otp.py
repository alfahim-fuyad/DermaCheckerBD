"""Forgot Password (6-digit e-mail OTP) tests.

Verifies the whole flow against the requirements — without any real SMTP
(the locmem backend captures outgoing mail):

1. The "Forgot password?" link renders on the existing login page.
2. A code is created and e-mailed for a registered address; the raw code is
   never stored (only its HMAC), and unknown addresses get the exact same
   response with no e-mail (no account enumeration).
3. Codes expire after 5 minutes, verify exactly once, and lock after 5
   wrong entries (brute-force protection).
4. Resending is throttled (60 s cooldown, 5 codes per e-mail per hour) and
   the reset endpoints are per-IP rate limited.
5. The new-password step is only reachable after a verified OTP, and the
   new password actually works for signing in afterwards.
6. Existing e-mail/password login is unaffected.
"""
import re
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core import mail
from django.core.cache import cache
from django.test import Client, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from apps.accounts.models import PasswordResetOTP
from apps.accounts import otp as otp_service
from apps.accounts import views as accounts_views

User = get_user_model()

LOCMEM_EMAIL = {"EMAIL_BACKEND": "django.core.mail.backends.locmem.EmailBackend"}


def latest_code():
    """Extract the 6-digit code from the subject of the last sent e-mail."""
    match = re.search(r"\b(\d{6})\b", mail.outbox[-1].subject)
    return match.group(1)


@override_settings(**LOCMEM_EMAIL)
class PasswordResetOTPTests(TestCase):
    def setUp(self):
        cache.clear()  # django-ratelimit counters live in the cache
        self.client = Client()
        self.user = User.objects.create_user(
            username="otpuser",
            email="otpuser@example.com",
            password="OldPass123!",
            first_name="Otp",
        )

    # --- Step 1: forgot password ------------------------------------------

    def test_login_page_shows_forgot_password_link(self):
        response = self.client.get(reverse("login"))
        self.assertContains(response, reverse("forgot_password"))

    def test_forgot_page_renders(self):
        response = self.client.get(reverse("forgot_password"))
        self.assertContains(response, 'name="email"')

    def test_registered_email_creates_hashed_otp_and_sends_mail(self):
        response = self.client.post(
            reverse("forgot_password"), {"email": "otpuser@example.com"}
        )
        self.assertRedirects(response, reverse("verify_otp"))
        self.assertEqual(len(mail.outbox), 1)
        code = latest_code()
        otp = PasswordResetOTP.objects.get(email__iexact="otpuser@example.com")
        # The raw code must never be stored — only its keyed HMAC.
        self.assertNotEqual(otp.code_hash, code)
        self.assertEqual(otp.code_hash, otp_service.hash_code("otpuser@example.com", code))
        self.assertEqual(otp.attempts, 0)
        self.assertIsNone(otp.used_at)
        # 5-minute expiry.
        expected_expiry = otp.created_at + timedelta(seconds=300)
        self.assertAlmostEqual(
            otp.expires_at.timestamp(), expected_expiry.timestamp(), delta=2
        )
        self.assertIn(code, mail.outbox[-1].body)
        self.assertIn("5 minutes", mail.outbox[-1].body)

    def test_unknown_email_gets_identical_response_and_no_mail(self):
        response_known = Client().post(
            reverse("forgot_password"), {"email": "otpuser@example.com"}
        )
        response_unknown = Client().post(
            reverse("forgot_password"), {"email": "ghost@example.com"}
        )
        self.assertRedirects(response_known, reverse("verify_otp"))
        self.assertRedirects(response_unknown, reverse("verify_otp"))
        self.assertEqual(response_known.status_code, response_unknown.status_code)
        self.assertEqual(len(mail.outbox), 1)  # only the registered address
        self.assertEqual(
            PasswordResetOTP.objects.filter(email__iexact="ghost@example.com").count(),
            0,
        )

    def test_authenticated_user_is_redirected(self):
        self.client.force_login(self.user)
        response = self.client.get(reverse("forgot_password"))
        self.assertRedirects(response, reverse("core:home"), fetch_redirect_response=False)

    # --- Step 2: verify OTP -----------------------------------------------

    def _request_code(self, email="otpuser@example.com"):
        self.client.post(reverse("forgot_password"), {"email": email})
        return latest_code()

    def test_verify_page_shows_masked_email(self):
        self._request_code()
        response = self.client.get(reverse("verify_otp"))
        self.assertContains(response, "o***@example.com")
        self.assertNotContains(response, "otpuser@example.com")

    def test_correct_code_advances_to_reset_step(self):
        code = self._request_code()
        response = self.client.post(reverse("verify_otp"), {"code": code})
        self.assertRedirects(response, reverse("reset_password"))
        otp = PasswordResetOTP.objects.get(email__iexact="otpuser@example.com")
        self.assertIsNotNone(otp.used_at)  # marked used — single use

    def test_wrong_code_rejected_and_attempts_recorded(self):
        code = self._request_code()
        response = self.client.post(reverse("verify_otp"), {"code": "000000"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "That code is invalid or has expired")
        otp = PasswordResetOTP.objects.get(email__iexact="otpuser@example.com")
        self.assertEqual(otp.attempts, 1)

    def test_expired_code_rejected(self):
        code = self._request_code()
        PasswordResetOTP.objects.update(expires_at=timezone.now() - timedelta(seconds=1))
        response = self.client.post(reverse("verify_otp"), {"code": code})
        self.assertContains(response, "That code is invalid or has expired")

    def test_code_cannot_be_reused(self):
        code = self._request_code()
        self.client.post(reverse("verify_otp"), {"code": code})
        self.client.post(reverse("reset_password"), {
            "new_password1": "FreshPass123!", "new_password2": "FreshPass123!",
        })
        # Replaying the same code must not work.
        response = self.client.post(reverse("verify_otp"), {"code": code}, follow=True)
        self.assertContains(response, "password-reset session has expired")

    def test_five_wrong_entries_lock_the_code(self):
        code = self._request_code()
        for _ in range(4):
            response = self.client.post(reverse("verify_otp"), {"code": "000000"})
            self.assertContains(response, "That code is invalid or has expired")
        response = self.client.post(reverse("verify_otp"), {"code": "000000"})
        self.assertContains(response, "Too many incorrect attempts")
        self.assertFalse(
            PasswordResetOTP.objects.filter(email__iexact="otpuser@example.com").exists()
        )
        # Even the correct code is dead now.
        response = self.client.post(reverse("verify_otp"), {"code": code})
        self.assertContains(response, "That code is invalid or has expired")

    def test_newest_code_supersedes_older_codes(self):
        first = self._request_code()
        # Backdate past the resend cooldown, then request another code.
        PasswordResetOTP.objects.update(
            created_at=timezone.now() - timedelta(seconds=61)
        )
        self.client.post(reverse("resend_otp"))
        self.assertEqual(len(mail.outbox), 2)
        second = latest_code()
        self.assertNotEqual(first, second)
        # The old code must no longer verify — only the newest one works.
        response = self.client.post(reverse("verify_otp"), {"code": first})
        self.assertContains(response, "That code is invalid or has expired")
        response = self.client.post(reverse("verify_otp"), {"code": second})
        self.assertRedirects(response, reverse("reset_password"))

    def test_resend_is_cooldown_limited(self):
        self._request_code()
        response = self.client.post(reverse("resend_otp"), follow=True)
        self.assertEqual(len(mail.outbox), 1)  # nothing extra was sent
        self.assertContains(response, "Please wait")

    def test_hourly_limit_blocks_further_codes(self):
        self._request_code()
        now = timezone.now()
        # Backdate every row (including the real one) past the resend
        # cooldown but within the last hour: 5 codes in 60 minutes.
        PasswordResetOTP.objects.update(created_at=now - timedelta(seconds=61))
        # Four more (the real one above makes five).
        for i in range(4):
            otp = PasswordResetOTP.objects.create(
                email="otpuser@example.com",
                code_hash=otp_service.hash_code("otpuser@example.com", f"12345{i}"),
                expires_at=now + timedelta(minutes=5),
            )
            PasswordResetOTP.objects.filter(pk=otp.pk).update(
                created_at=now - timedelta(seconds=61)
            )
        self.assertEqual(
            PasswordResetOTP.objects.filter(email__iexact="otpuser@example.com").count(),
            5,
        )
        response = self.client.post(reverse("resend_otp"), follow=True)
        self.assertEqual(len(mail.outbox), 1)  # nothing extra was sent
        self.assertContains(response, "too many codes")

    def test_reset_endpoints_are_per_ip_rate_limited(self):
        client = Client()
        limited_seen = False
        for _ in range(11):  # default limit is 10/m
            response = client.post(
                reverse("forgot_password"), {"email": "ghost@example.com"}
            )
            if response.status_code == 429:
                limited_seen = True
                break
        self.assertTrue(limited_seen)

    # --- Step 3: set the new password -------------------------------------

    def test_reset_requires_verified_otp(self):
        self._request_code()  # session token is still at the "request" stage
        response = self.client.get(reverse("reset_password"))
        self.assertRedirects(response, reverse("forgot_password"))

    def test_reset_session_token_expires(self):
        token = accounts_views._make_reset_token("a@b.com", accounts_views._STAGE_VERIFIED)
        self.assertEqual(
            accounts_views._read_reset_token(token, accounts_views._STAGE_VERIFIED, 30),
            "a@b.com",
        )
        self.assertIsNone(
            accounts_views._read_reset_token(token, accounts_views._STAGE_VERIFIED, 0)
        )
        # A request-stage token must not open the reset step.
        request_token = accounts_views._make_reset_token("a@b.com", accounts_views._STAGE_REQUEST)
        self.assertIsNone(
            accounts_views._read_reset_token(
                request_token, accounts_views._STAGE_VERIFIED, 30
            )
        )

    def test_full_flow_changes_password_and_signs_in(self):
        code = self._request_code()
        self.client.post(reverse("verify_otp"), {"code": code})
        response = self.client.post(reverse("reset_password"), {
            "new_password1": "FreshPass123!",
            "new_password2": "FreshPass123!",
        })
        self.assertRedirects(response, reverse("login"))
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("FreshPass123!"))
        self.assertFalse(self.user.check_password("OldPass123!"))
        # All codes for the e-mail are gone after a successful reset.
        self.assertFalse(
            PasswordResetOTP.objects.filter(email__iexact="otpuser@example.com").exists()
        )
        # A confirmation e-mail is sent.
        self.assertEqual(len(mail.outbox), 2)
        self.assertIn("password was changed", mail.outbox[-1].subject)
        # The reset token is cleared — the page is no longer reachable.
        response = self.client.get(reverse("reset_password"))
        self.assertRedirects(response, reverse("forgot_password"))
        # The user can sign in with the new password (and not the old one).
        self.assertTrue(self.client.login(username="otpuser", password="FreshPass123!"))
        self.assertFalse(self.client.login(username="otpuser", password="OldPass123!"))

    def test_mismatched_new_passwords_rejected(self):
        code = self._request_code()
        self.client.post(reverse("verify_otp"), {"code": code})
        response = self.client.post(reverse("reset_password"), {
            "new_password1": "FreshPass123!",
            "new_password2": "Different123!",
        })
        self.assertEqual(response.status_code, 200)
        self.user.refresh_from_db()
        self.assertTrue(self.user.check_password("OldPass123!"))

    def test_weak_password_rejected_by_validators(self):
        code = self._request_code()
        self.client.post(reverse("verify_otp"), {"code": code})
        response = self.client.post(reverse("reset_password"), {
            "new_password1": "12345678",
            "new_password2": "12345678",
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "common")  # CommonPasswordValidator message

    # --- Unit bits ---------------------------------------------------------

    def test_mask_email(self):
        self.assertEqual(otp_service.mask_email("someone@gmail.com"), "s***@gmail.com")
        self.assertEqual(otp_service.mask_email("a@b.co"), "a***@b.co")
        self.assertEqual(otp_service.mask_email("not-an-email"), "not-an-email")

    def test_generate_code_is_six_digits(self):
        for _ in range(200):
            code = otp_service.generate_code()
            self.assertRegex(code, r"^\d{6}$")

    def test_client_ip_prefers_last_forwarded_hop(self):
        from django.test import RequestFactory

        request = RequestFactory().get("/", HTTP_X_FORWARDED_FOR="1.2.3.4, 10.0.0.9")
        self.assertEqual(otp_service.client_ip(request), "10.0.0.9")
        request = RequestFactory().get("/", HTTP_X_FORWARDED_FOR="garbage")
        self.assertEqual(otp_service.client_ip(request), "127.0.0.1")
