from allauth.socialaccount.adapter import DefaultSocialAccountAdapter

from apps.accounts.models import PatientProfile

class DermaSocialAccountAdapter(DefaultSocialAccountAdapter):
    """Allauth adapter that finishes a Google sign-up like a local one."""

    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        self._populate_profile_data(user, sociallogin)
        return user

    def _populate_profile_data(self, user, sociallogin):
        """Copy the provider profile name and ensure the PatientProfile row."""
        data = sociallogin.account.extra_data or {}

        changed = False
        if not (user.first_name or user.last_name):
            given = str(data.get("given_name") or "").strip()
            family = str(data.get("family_name") or "").strip()
            full = str(data.get("name") or "").strip()
            if not (given or family) and full:
                parts = full.split(maxsplit=1)
                given = parts[0]
                family = parts[1] if len(parts) > 1 else ""
            if given or family:
                user.first_name = given
                user.last_name = family
                changed = True
        if changed:
            user.save()

        # Same lazily-created row profile_view would make; creating it here
        PatientProfile.objects.get_or_create(user=user)
