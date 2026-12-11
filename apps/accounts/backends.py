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
            User().set_password(password)
        return None
