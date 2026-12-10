from django.contrib import admin

from .models import PatientProfile, PasswordResetOTP


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "sex", "age", "location")
    search_fields = ("user__username", "user__first_name", "user__last_name", "phone")


@admin.register(PasswordResetOTP)
class PasswordResetOTPAdmin(admin.ModelAdmin):
    """Read-only view of issued codes (only hashes are stored, never codes)."""

    list_display = ("email", "created_at", "expires_at", "used_at", "attempts", "request_ip")
    list_filter = ("created_at",)
    search_fields = ("email",)
    readonly_fields = ("email", "code_hash", "created_at", "expires_at", "used_at", "attempts", "request_ip")

    def has_add_permission(self, request):
        return False
