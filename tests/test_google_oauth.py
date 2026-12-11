"""Google Sign-In (django-allauth) tests.

Verifies, without real Google credentials (the OAuth2 token exchange and
the userinfo call are mocked):

1. The Google button renders on the existing login/signup pages only when
   the env credentials are configured.
2. Existing username/password authentication keeps working unchanged.
3. A new Google user is created automatically (with an unusable password,
   profile name copied and a PatientProfile row).
4. A Google login whose e-mail matches an existing local account is linked
   to that account — no duplicate user, history stays attached.
5. An UNVERIFIED e-mail is never auto-linked (secure by design).
6. Cancelling the Google consent screen is handled gracefully.
"""
from unittest import mock
from urllib.parse import parse_qs, urlparse

from django.contrib.auth import get_user_model
from django.test import Client, TestCase, override_settings
from django.urls import reverse

from apps.accounts.models import PatientProfile
from apps.predictor.models import PredictionRecord

from allauth.socialaccount.models import SocialAccount

User = get_user_model()

GOOGLE_OAUTH_SETTINGS = {
    "google": {
        "FLOWS": ["oauth2"],
        "APPS": [
            {
                "client_id": "test-client-id.apps.googleusercontent.com",
                "secret": "test-client-secret",
                "settings": {"scope": ["openid", "email", "profile"]},
            }
        ],
    }
}

GOOGLE_USERINFO = "https://www.googleapis.com/oauth2/v2/userinfo"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"


class FakeResponse:
    """Minimal requests.Response stand-in for allauth's OAuth2Client."""

    def __init__(self, status_code, payload):
        self.status_code = status_code
        self._payload = payload
        self.headers = {"content-type": "application/json"}
        self.text = __import__("json").dumps(payload)
        self.content = self.text.encode()
        self.ok = status_code < 400

    def json(self):
        return self._payload


def fake_google_session(userinfo):
    """A requests.Session mock that answers allauth's two outgoing calls.

    allauth uses ``with get_adapter().get_requests_session() as sess:``, so the
    mock must return itself from ``__enter__`` for the side effects to be seen.
    """
    session = mock.MagicMock()
    session.__enter__.return_value = session
    session.__exit__.return_value = False

    def fake_request(method, url, **kwargs):
        assert url == GOOGLE_TOKEN_URL, f"unexpected token URL {url}"
        return FakeResponse(200, {"access_token": "fake-access-token"})

    def fake_get(url, **kwargs):
        assert url == GOOGLE_USERINFO, f"unexpected userinfo URL {url}"
        return FakeResponse(200, userinfo)

    session.request.side_effect = fake_request
    session.get.side_effect = fake_get
    return session


def oauth_settings(**kwargs):
    """override_settings helper with Google credentials configured."""
    return override_settings(
        GOOGLE_OAUTH_ENABLED=True,
        SOCIALACCOUNT_PROVIDERS=GOOGLE_OAUTH_SETTINGS,
        **kwargs,
    )


def complete_google_login(self, userinfo, next_url=None):
    """Drive the full OAuth handshake against mocked Google endpoints.

    Returns the callback response.
    """
    start_url = reverse("google_login")
    if next_url:
        start_url += f"?next={next_url}"
    response = self.client.get(start_url)
    assert response.status_code == 302, response.status_code
    query = parse_qs(urlparse(response["Location"]).query)
    callback = reverse("google_callback")
    callback += f"?code=fake-auth-code&state={query['state'][0]}"
    session = fake_google_session(userinfo)
    with mock.patch(
        "allauth.socialaccount.adapter.DefaultSocialAccountAdapter."
        "get_requests_session",
        return_value=session,
    ):
        return self.client.get(callback)


@oauth_settings()
class GoogleButtonTests(TestCase):
    """The Google button appears on the existing auth pages."""

    def test_login_page_shows_google_button(self):
        response = self.client.get(reverse("login"))
        self.assertEqual(response.status_code, 200)
        body = response.content.decode()
        self.assertIn("btn-google", body)
        self.assertIn("Continue with Google", body)
        self.assertIn("/oauth/google/login/", body)

    def test_signup_page_shows_google_button(self):
        response = self.client.get(reverse("account_signup"))
        self.assertEqual(response.status_code, 200)
        self.assertIn("btn-google", response.content.decode())

    def test_login_button_preserves_next_parameter(self):
        response = self.client.get(reverse("login") + "?next=/predict/")
        self.assertIn("next=%2Fpredict%2F", response.content.decode())

    def test_button_hidden_without_env_credentials(self):
        with override_settings(GOOGLE_OAUTH_ENABLED=False):
            response = self.client.get(reverse("login"))
            self.assertEqual(response.status_code, 200)
            self.assertNotIn("btn-google", response.content.decode())

    def test_oauth_start_redirects_to_google_consent(self):
        response = self.client.get(reverse("google_login"))
        self.assertEqual(response.status_code, 302)
        location = response["Location"]
        self.assertTrue(location.startswith("https://accounts.google.com/"))
        self.assertIn("client_id=test-client-id", location)
        self.assertIn("oauth%2Fgoogle%2Flogin%2Fcallback", location)


class PasswordAuthRegressionTests(TestCase):
    """Email/password authentication keeps working exactly as before."""

    def test_password_login_still_works(self):
        user = User.objects.create_user(username="olduser", password="S3curePass!")
        response = self.client.post(
            reverse("login"),
            {"username": "olduser", "password": "S3curePass!"},
        )
        self.assertRedirects(response, "/", fetch_redirect_response=False)
        self.assertIn("_auth_user_id", self.client.session)
        dashboard = self.client.get(reverse("account_dashboard"))
        self.assertEqual(dashboard.status_code, 200)

    def test_password_signup_still_works(self):
        response = self.client.post(
            reverse("account_signup"),
            {
                "username": "newlocal",
                "password1": "S3curePass!",
                "password2": "S3curePass!",
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username="newlocal").exists())
        self.assertTrue(
            User.objects.get(username="newlocal").has_usable_password()
        )


@oauth_settings()
class NewGoogleUserTests(TestCase):
    """A brand-new Google user gets an account automatically."""

    def setUp(self):
        self.client = Client()

    def test_new_google_user_created_and_signed_in(self):
        userinfo = {
            "sub": "google-uid-123",
            "email": "rabbi.new@gmail.com",
            "email_verified": True,
            "name": "Rabbi Hasan",
            "given_name": "Rabbi",
            "family_name": "Hasan",
        }
        response = complete_google_login(self, userinfo)

        # Signed in and redirected to the same landing page as a password login.
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response["Location"], "/")
        self.assertIn("_auth_user_id", self.client.session)

        user = User.objects.get(email="rabbi.new@gmail.com")
        self.assertEqual(user.first_name, "Rabbi")
        self.assertEqual(user.last_name, "Hasan")
        self.assertFalse(user.has_usable_password())  # Google-only account
        self.assertTrue(
            SocialAccount.objects.filter(user=user, provider="google").exists()
        )
        # PatientProfile row exists so every feature sees the same shape.
        self.assertTrue(PatientProfile.objects.filter(user=user).exists())

    def test_new_google_user_can_use_dashboard_and_profile(self):
        complete_google_login(
            self,
            {
                "sub": "google-uid-456",
                "email": "amina.k@gmail.com",
                "email_verified": True,
                "name": "Amina Khatun",
                "given_name": "Amina",
                "family_name": "Khatun",
            },
        )
        user = User.objects.get(email="amina.k@gmail.com")
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse("account_dashboard")).status_code, 200)
        self.assertEqual(self.client.get(reverse("account_profile")).status_code, 200)


@oauth_settings()
class ExistingEmailTests(TestCase):
    """A matching e-mail is linked — never duplicated."""

    def setUp(self):
        self.client = Client()
        self.existing = User.objects.create_user(
            username="existinguser",
            email="olduser@gmail.com",
            password="S3curePass!",
        )
        # Prediction history owned by the local account.
        PredictionRecord.objects.create(
            user=self.existing,
            reference_id="OAUTHTEST01",
            image="predictions/test.jpg",
            image_name="test.jpg",
            predicted_class="mel",
            predicted_name="Melanoma",
            category="Malignant",
            confidence=0.83,
            probabilities={"mel": 0.83},
        )

    def test_existing_email_linked_without_duplicate(self):
        response = complete_google_login(
            self,
            {
                "sub": "google-uid-789",
                "email": "olduser@gmail.com",
                "email_verified": True,
                "name": "Old User",
                "given_name": "Old",
                "family_name": "User",
            },
        )
        # Signed in, and it is THE existing account.
        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            int(self.client.session["_auth_user_id"]), self.existing.pk
        )
        # No duplicate user was created.
        self.assertEqual(User.objects.filter(email="olduser@gmail.com").count(), 1)
        self.assertEqual(User.objects.count(), 1)
        # allauth's e-mail authentication logs the user in WITHOUT storing a
        # linked SocialAccount row (documented allauth behaviour): the Google
        # identity is re-verified against the verified e-mail on every login.
        self.assertFalse(
            SocialAccount.objects.filter(user=self.existing, provider="google").exists()
        )
        # History survived and still belongs to the same account.
        self.assertTrue(
            PredictionRecord.objects.filter(
                user=self.existing, reference_id="OAUTHTEST01"
            ).exists()
        )

    def test_unverified_email_is_not_auto_linked(self):
        """No provider-verified e-mail => no silent login into the account."""
        response = complete_google_login(
            self,
            {
                "sub": "google-uid-999",
                "email": "olduser@gmail.com",
                "email_verified": False,
            },
        )
        # The existing account was NOT silently logged in.
        self.assertNotIn("_auth_user_id", self.client.session)
        # And no duplicate account was created either.
        self.assertEqual(User.objects.count(), 1)


@oauth_settings()
class CancelledConsentTests(TestCase):
    """Cancelling on Google's consent screen lands on a branded page."""

    def test_access_denied_shows_branded_cancelled_page(self):
        # Google reports cancellation as error=access_denied. The callback
        # requires a valid state parameter first (like the real flow), then
        # allauth redirects to the "login cancelled" page, which we brand via
        # our own override template.
        start = self.client.get(reverse("google_login"))
        state = parse_qs(urlparse(start["Location"]).query)["state"][0]
        response = self.client.get(
            reverse("google_callback") + f"?error=access_denied&state={state}"
        )
        self.assertEqual(response.status_code, 302)
        followed = self.client.get(response["Location"])
        self.assertEqual(followed.status_code, 200)
        body = followed.content.decode()
        self.assertIn("DermaCheckerBD", body)  # branding intact

    def test_oauth_error_renders_branded_error_page(self):
        # Any other OAuth error renders our socialaccount/authentication_error
        # override (allauth deliberately serves it with HTTP 401).
        response = self.client.get(reverse("google_callback") + "?error=server_error")
        self.assertEqual(response.status_code, 401)
        body = response.content.decode()
        self.assertIn("DermaCheckerBD", body)
        self.assertIn("Sign-in could not be completed", body)
