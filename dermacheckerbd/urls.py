"""dermacheckerbd URL configuration."""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.http import JsonResponse
from django.views.generic import RedirectView

from allauth.urls import build_provider_urlpatterns


def healthz(request):
    """Lightweight health-check endpoint for Render / uptime monitors."""
    return JsonResponse({"status": "ok"})


# Custom error handlers that render our localized 404/500 templates.
# Django looks up these names in the ROOT_URLCONF module.
handler404 = "dermacheckerbd.urls.custom_404"
handler500 = "dermacheckerbd.urls.custom_500"


def custom_404(request, exception=None):
    """Render the localized 404 page instead of Django's default."""
    from django.shortcuts import render
    return render(request, "404.html", status=404)


def custom_500(request):
    """Render the localized 500 page instead of Django's default."""
    from django.shortcuts import render
    return render(request, "500.html", status=500)


urlpatterns = [
    path("admin/", admin.site.urls),
    path("healthz/", healthz, name="health_check"),
    path("", include("apps.core.urls")),
    path("accounts/", include("apps.accounts.urls")),
    # Google Sign-In (django-allauth), mounted at /oauth/ because the
    # /accounts/ prefix already belongs to the accounts app.
    #
    # Only the OAuth provider endpoints (+ socialaccount error / signup
    # handlers) are mounted — NOT allauth.urls wholesale — because allauth's
    # "account_signup" URL name would otherwise collide with the accounts
    # app's own "account_signup" name (Django's reverse() resolves the last
    # registration, which would silently hijack the signup link).
    #
    # Callback URL for Google Cloud Console:
    #   /oauth/google/login/callback/
    path(
        "oauth/",
        include([
            # allauth's internals (cancelled / error pages, social-signup
            # interstitial) reverse the name "account_login"; point that alias
            # at our real login page. ("account_signup" already resolves to the
            # accounts app's own signup view — no alias needed.)
            path(
                "login/",
                RedirectView.as_view(url="/accounts/login/", permanent=False),
                name="account_login",
            ),
            *build_provider_urlpatterns(),
            path("social/", include("allauth.socialaccount.urls")),
        ]),
    ),
    path("predict/", include("apps.predictor.urls")),
    path("quality/", include("apps.photo_guide.urls")),
    path("reliability/", include("apps.reliability.urls")),
    path("multi/", include("apps.multi_image.urls")),
    path("tracker/", include("apps.tracker.urls")),
    path("chatbot/", include("apps.chatbot.urls")),
    path("similar/", include("apps.similar_cases.urls")),
    path("disease/", include("apps.education.urls")),
    path("warning-signs/", include("apps.questionnaire.urls")),
    path("doctors/", include("apps.doctors.urls")),
    path("api/", include("apps.api.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / "static")
