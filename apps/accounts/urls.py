from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path("signup/", views.signup_view, name="account_signup"),
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html",
            # First field accepts a username OR the account's e-mail address
            # (lookup in apps/accounts/backends.py); password behaviour
            # unchanged.
            authentication_form=views.EmailOrUsernameAuthenticationForm,
        ),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile_view, name="account_profile"),
    path("dashboard/", views.dashboard_view, name="account_dashboard"),
    # Forgot Password (6-digit e-mail OTP) — see apps/accounts/otp.py
    path("forgot-password/", views.forgot_password_view, name="forgot_password"),
    path("verify-otp/", views.verify_otp_view, name="verify_otp"),
    path("resend-otp/", views.resend_otp_view, name="resend_otp"),
    path("reset-password/", views.reset_password_view, name="reset_password"),
]
