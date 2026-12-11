"""Authentication backend: sign in with a username OR a registered e-mail.

Extends Django's ``ModelBackend`` so every existing behaviour is preserved:

- password checking, ``is_active`` rejection and all permission methods
  come straight from ``ModelBackend`` (unchanged);
- Google Sign-In is handled by allauth's own backend, which stays configured
  in parallel (see AUTHENTICATION_BACKENDS in settings.py).

The only difference from ``ModelBackend`` is the account lookup during
``authenticate()``: the identifier submitted in the login form's single
"Username or email" field is matched against the username OR the e-mail
address (both case-insensitively), so the same password field and login
button work for either credential.
"""
from django.contrib.auth import get_user_model
from django.contrib.auth.backends import ModelBackend
from django.db.models import Q


class EmailOrUsernameModelBackend(ModelBackend):
    """Authenticate with either a username or the account's e-mail address."""

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None:
            username = kwargs.get(get_user_model().USERNAME_FIELD)
        if username is None or password is None:
            return None

        identifier = str(username).strip()
        if not identifier:
            return None

        User = get_user_model()
        # Match the identifier against the username OR the e-mail address,
        # both case-insensitively. Accounts with a blank e-mail can never be
        # matched by e-mail, so only genuinely registered addresses work.
        candidates = User.objects.filter(
            Q(username__iexact=identifier)
            | (Q(email__iexact=identifier) & ~Q(email=""))
        )

        for user in candidates:
            # Handles the (unlikely) case of several accounts sharing one
            # e-mail: the first account whose password matches signs in.
            if user.check_password(password) and self.user_can_authenticate(user):
                return user

        if not candidates.exists():
            # Mirror ModelBackend's timing hygiene: run one dummy hash when
            # no account matched so the response time stays comparable.
            User().set_password(password)
        return None
