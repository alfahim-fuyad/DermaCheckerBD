"""
Django settings for dermacheckerbd (Skin Cancer Prediction Website).

Environment-driven configuration:
- Local dev: SQLite + debug
- Production (Render/Neon): PostgreSQL via DATABASE_URL, secure cookies, WhiteNoise

 NEVER commit real secrets to git. Use .env locally, Render env vars in prod.
"""
from pathlib import Path
import os
import dj_database_url
from dotenv import load_dotenv
from django.core.exceptions import ImproperlyConfigured
from dermacheckerbd.storage import resolve_media_storage_backend

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# --- Core ---
_configured_secret_key = os.environ.get("DJANGO_SECRET_KEY", "").strip()
SECRET_KEY = _configured_secret_key or (
    "dev-insecure-secret-key-change-me-in-production-please-32chars"
)
DEBUG = os.environ.get("DJANGO_DEBUG", "True").lower() in ("1", "true", "yes")
if not DEBUG and not _configured_secret_key:
    raise ImproperlyConfigured(
        "DJANGO_SECRET_KEY must be set when DJANGO_DEBUG is False."
    )
CLOUDINARY_URL = os.environ.get("CLOUDINARY_URL", "").strip()
DEFAULT_MEDIA_STORAGE = resolve_media_storage_backend(DEBUG, CLOUDINARY_URL)
ALLOWED_HOSTS = os.environ.get(
    "DJANGO_ALLOWED_HOSTS",
    "localhost,127.0.0.1,0.0.0.0,.onrender.com,.replit.dev",
).split(",")
RENDER_EXTERNAL_HOSTNAME = os.environ.get("RENDER_EXTERNAL_HOSTNAME")
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS += [RENDER_EXTERNAL_HOSTNAME]

# Replit serves preview requests through pike.replit.dev origins, often on
# port 5000. Allow those browser origins for Django's CSRF check, plus any
# explicitly configured deployment origins.
CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",")
    if origin.strip()
]
if DEBUG:
    CSRF_TRUSTED_ORIGINS += [
        "https://*.pike.replit.dev:5000",
        "https://*.replit.dev:5000",
    ]
for domain_var in ("REPLIT_DEV_DOMAIN", "REPLIT_DOMAINS"):
    for domain in os.environ.get(domain_var, "").split(","):
        domain = domain.strip()
        if domain:
            origin = domain if "://" in domain else f"https://{domain}"
            CSRF_TRUSTED_ORIGINS.append(origin)
CSRF_TRUSTED_ORIGINS = list(dict.fromkeys(CSRF_TRUSTED_ORIGINS))

# --- Apps ---
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "cloudinary_storage",
    "cloudinary",
    # 3rd-party
    "rest_framework",
    "rest_framework.authtoken",
    "crispy_forms",
    "crispy_bootstrap5",
    "django_ratelimit",
    # Google Sign-In (django-allauth, OAuth 2.0 social login)
    "allauth",
    "allauth.account",
    "allauth.socialaccount",
    "allauth.socialaccount.providers.google",
    # Local apps
    "apps.common",
    "apps.core",
    "apps.accounts",
    "apps.predictor",
    "apps.photo_guide",
    "apps.reliability",
    "apps.multi_image",
    "apps.tracker",
    "apps.chatbot",
    "apps.similar_cases",
    "apps.education",
    "apps.questionnaire",
    "apps.doctors",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    # Required by django-allauth 65+ (Google Sign-In).
    "allauth.account.middleware.AccountMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "dermacheckerbd.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "apps.core.context_processors.feature_flags",
            ],
        },
    },
]

WSGI_APPLICATION = "dermacheckerbd.wsgi.application"
ASGI_APPLICATION = "dermacheckerbd.asgi.application"

# --- Database ---
# DATABASE_URL wins for hosted databases. A separate LOCAL_DB_* configuration
# supports a native PostgreSQL installation on a developer's own computer
# without changing the Replit preview's SQLite default.
DATABASE_URL = os.environ.get("DATABASE_URL", "")
if not DEBUG and not DATABASE_URL.strip():
    raise ImproperlyConfigured(
        "DATABASE_URL must be set for production; use the Neon PostgreSQL URL."
    )
if DATABASE_URL and not DATABASE_URL.startswith("file:"):
    DATABASES = {"default": dj_database_url.parse(DATABASE_URL, conn_max_age=600, ssl_require=True)}
elif DATABASE_URL.startswith("file:"):
    # Honor an explicitly configured SQLite file URL.
    sqlite_path = DATABASE_URL[len("file:"):]
    sqlite_path = "/" + sqlite_path.lstrip("/") if not sqlite_path.startswith("/") else sqlite_path
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": sqlite_path,
        }
    }
elif os.environ.get("LOCAL_DB_HOST", "").strip():
    local_db_name = os.environ.get("LOCAL_DB_NAME", "").strip()
    local_db_user = os.environ.get("LOCAL_DB_USER", "").strip()
    if not local_db_name or not local_db_user:
        from django.core.exceptions import ImproperlyConfigured

        raise ImproperlyConfigured(
            "LOCAL_DB_NAME and LOCAL_DB_USER are required when LOCAL_DB_HOST is set."
        )
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": local_db_name,
            "USER": local_db_user,
            "PASSWORD": os.environ.get("LOCAL_DB_PASSWORD", ""),
            "HOST": os.environ["LOCAL_DB_HOST"].strip(),
            "PORT": os.environ.get("LOCAL_DB_PORT", "5432"),
            "CONN_MAX_AGE": 60,
            "OPTIONS": {
                "sslmode": os.environ.get("LOCAL_DB_SSLMODE", "disable").strip(),
            },
        }
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": str(BASE_DIR / "db" / "db.sqlite3"),
        }
    }

# --- Auth ---
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "core:home"
LOGOUT_REDIRECT_URL = "core:home"

# --- Google Sign-In (django-allauth) ---
# The first backend extends Django's ModelBackend and accepts the username
# OR the registered e-mail address with the same password field (all
# ModelBackend behaviour — password checks, permissions, is_active — is
# unchanged). allauth's backend adds Google OAuth 2.0 on top (both active).
AUTHENTICATION_BACKENDS = [
    "apps.accounts.backends.EmailOrUsernameModelBackend",
    "allauth.account.auth_backends.AuthenticationBackend",
]

# Credentials come from environment variables (set in .env locally and in the
# Render dashboard in production). With settings-based provider config no
# SocialApp database row is required. Leave both blank to disable the Google
# button entirely (the templates hide it via the google_oauth_enabled flag).
_GOOGLE_CLIENT_ID = os.environ.get("GOOGLE_CLIENT_ID", "").strip()
_GOOGLE_CLIENT_SECRET = os.environ.get("GOOGLE_CLIENT_SECRET", "").strip()
# Templates hide the Google button when credentials are not configured,
# so the login/signup pages never show a broken button.
GOOGLE_OAUTH_ENABLED = bool(_GOOGLE_CLIENT_ID and _GOOGLE_CLIENT_SECRET)
SOCIALACCOUNT_PROVIDERS = {
    "google": {
        # Classic OAuth 2.0 flow (works with any Google Cloud project; does not
        # require the Google Identity Services / OIDC "native" flow).
        "FLOWS": ["oauth2"],
        "APPS": [
            {
                "client_id": _GOOGLE_CLIENT_ID,
                "secret": _GOOGLE_CLIENT_SECRET,
                "settings": {
                    "scope": ["openid", "email", "profile"],
                    "auth_params": {"access_type": "online"},
                },
            }
        ],
    }
}

# New Google users get an account automatically; their password stays unusable
# (they can only sign in with Google unless they set a password later).
SOCIALACCOUNT_AUTO_SIGNUP = True
SOCIALACCOUNT_STORE_TOKENS = False
# allauth 65+ defaults this to False, which renders an extra "Sign In"
# confirmation page before redirecting to Google. The UI uses a direct
# anchor button, so the click should go straight to Google's consent screen.
SOCIALACCOUNT_LOGIN_ON_GET = True

# Auto-link a Google login to an existing local account when the e-mail
# matches, so no duplicate account is created. This is safe for Google because
# Google verifies e-mail ownership; allauth only links when the provider marks
# the e-mail as verified (an unverified e-mail never links).
SOCIALACCOUNT_EMAIL_AUTHENTICATION = True
SOCIALACCOUNT_EMAIL_AUTHENTICATION_AUTO_LINK = True

# The existing password signup does not send e-mail verification, so keep the
# same behaviour for Google sign-ups (no e-mail is sent; login is immediate).
ACCOUNT_EMAIL_VERIFICATION = "none"
# allauth 65+ replacement for the deprecated ACCOUNT_EMAIL_REQUIRED: the
# social account always stores the Google e-mail; the project's own signup
# view is unaffected (it uses Django's UserCreationForm, not allauth forms).
ACCOUNT_SIGNUP_FIELDS = ["email*", "username*"]

# After Google signs the user in / signs them up, land on the same page as a
# password login (dashboard behaviour unchanged).
ACCOUNT_LOGIN_REDIRECT_URL = LOGIN_REDIRECT_URL
ACCOUNT_LOGOUT_REDIRECT_URL = LOGOUT_REDIRECT_URL

# Custom adapter: copies the Google profile name onto the user and creates the
# PatientProfile row on first sign-up so every downstream feature (profile,
# doctors panel, PDF reports) sees the same shape of account as email signup.
SOCIALACCOUNT_ADAPTER = "apps.accounts.adapters.DermaSocialAccountAdapter"

# --- Email (Gmail SMTP — used for the Forgot Password 6-digit OTP) ---
# Free Gmail SMTP: set EMAIL_HOST_USER to a Gmail address and
# EMAIL_HOST_PASSWORD to a 16-character App Password (NOT the normal Gmail
# password). See README "Forgot Password (Email OTP)" for the walkthrough.
# With both blank (local dev default) e-mails are printed to the runserver
# console instead, so the whole OTP flow is testable without credentials.
_EMAIL_HOST_USER = os.environ.get("EMAIL_HOST_USER", "").strip()
_EMAIL_HOST_PASSWORD = os.environ.get("EMAIL_HOST_PASSWORD", "").strip()
EMAIL_BACKEND = os.environ.get(
    "EMAIL_BACKEND",
    "django.core.mail.backends.smtp.EmailBackend"
    if (_EMAIL_HOST_USER and _EMAIL_HOST_PASSWORD)
    else "django.core.mail.backends.console.EmailBackend",
)
EMAIL_HOST = os.environ.get("EMAIL_HOST", "smtp.gmail.com")
EMAIL_PORT = int(os.environ.get("EMAIL_PORT", "587"))
EMAIL_USE_TLS = os.environ.get("EMAIL_USE_TLS", "True").lower() in ("1", "true", "yes")
EMAIL_USE_SSL = os.environ.get("EMAIL_USE_SSL", "False").lower() in ("1", "true", "yes")
EMAIL_HOST_USER = _EMAIL_HOST_USER
EMAIL_HOST_PASSWORD = _EMAIL_HOST_PASSWORD
# Seconds before an SMTP connection is abandoned (Render free tier: keep short).
EMAIL_TIMEOUT = int(os.environ.get("EMAIL_TIMEOUT", "15"))
DEFAULT_FROM_EMAIL = (
    os.environ.get("DEFAULT_FROM_EMAIL", "").strip()
    or _EMAIL_HOST_USER
    or "DermaCheckerBD <no-reply@dermacheckerbd.local>"
)
SERVER_EMAIL = DEFAULT_FROM_EMAIL

# --- Forgot Password (email OTP) tunables ---
PASSWORD_RESET_OTP_TTL_SECONDS = int(os.environ.get("PASSWORD_RESET_OTP_TTL_SECONDS", "300"))  # 5 minutes
PASSWORD_RESET_OTP_MAX_ATTEMPTS = int(os.environ.get("PASSWORD_RESET_OTP_MAX_ATTEMPTS", "5"))  # wrong tries per code
PASSWORD_RESET_RESEND_COOLDOWN_SECONDS = int(os.environ.get("PASSWORD_RESET_RESEND_COOLDOWN_SECONDS", "60"))
PASSWORD_RESET_HOURLY_LIMIT = int(os.environ.get("PASSWORD_RESET_HOURLY_LIMIT", "5"))  # codes per email per hour
# Per-IP cap on the reset endpoints (django-ratelimit syntax).
PASSWORD_RESET_IP_RATE_LIMIT = os.environ.get("PASSWORD_RESET_IP_RATE_LIMIT", "10/m")
# How long after a verified OTP the user may still submit the new password.
PASSWORD_RESET_VERIFIED_TTL_SECONDS = int(os.environ.get("PASSWORD_RESET_VERIFIED_TTL_SECONDS", "600"))

# Resolve the visitor IP from X-Forwarded-For (added by Render's proxy) so
# per-IP rate limits apply per visitor, not per proxy. Safe behind any proxy
# that appends to the header; env-overridable (unset to use REMOTE_ADDR).
RATELIMIT_IP_META_KEY = os.environ.get(
    "RATELIMIT_IP_META_KEY", "apps.accounts.otp.client_ip"
)

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
     "OPTIONS": {"min_length": 8}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# --- Internationalization ---
LANGUAGE_CODE = "en-us"
LANGUAGES = [
    ("en", "English"),
    ("bn", "বাংলা"),
]
LANGUAGE_COOKIE_NAME = "derma_lang"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# --- Static & Media ---
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

# --- Profile photo (avatar) uploads on the profile page ---
# Maximum accepted profile-photo size (default 5 MB); validated in
# apps/accounts/views.py (AvatarForm) in addition to Django's image checks.
PROFILE_AVATAR_MAX_BYTES = int(
    os.environ.get("PROFILE_AVATAR_MAX_BYTES", str(5 * 1024 * 1024))
)
STORAGES = {
    "default": {
        "BACKEND": DEFAULT_MEDIA_STORAGE,
    },
    "staticfiles": {
        "BACKEND": (
            "whitenoise.storage.CompressedManifestStaticFilesStorage"
            if not DEBUG
            else "django.contrib.staticfiles.storage.StaticFilesStorage"
        ),
    },
}

# --- Default primary key field ---
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# --- Cache (django-ratelimit prefers Redis/Memcached; we use LocMem for dev) ---
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
        "LOCATION": "dermacheckerbd-dev",
    }
}

# django-ratelimit system checks: LocMemCache does not support atomic increment.
# For local dev (single worker), this is acceptable. In production, switch CACHES
# to Redis or Memcached. See README for production cache setup.
SILENCED_SYSTEM_CHECKS = ["django_ratelimit.E003", "django_ratelimit.W001"]

# --- Django REST Framework (mobile app API) ---
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        # SessionAuthentication keeps existing browser views working;
        # TokenAuthentication is what the Flutter app uses.
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.TokenAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
}

# --- Crispy ---
CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"

# --- Security (production hardening) ---
if not DEBUG:
    SECURE_HSTS_SECONDS = 60 * 60 * 24 * 30
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
    SECURE_SSL_REDIRECT = os.environ.get("DJANGO_SECURE_SSL_REDIRECT", "True").lower() in ("1", "true", "yes")
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SECURE_CONTENT_TYPE_NOSNIFF = True
    SECURE_BROWSER_XSS_FILTER = True
    X_FRAME_OPTIONS = "DENY"

# --- File upload limits ---
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024  # 10 MB hard ceiling
FILE_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024

# --- Project-specific feature flags & config ---

# ML model integration
# 'keras' = fine-tuned ResNet50 model supplied with this project
# 'mock' = deterministic mock prediction backend for tests/demos
# 'onnx'  = optional ONNX backend (not bundled)
ML_MODEL_BACKEND = os.environ.get("ML_MODEL_BACKEND", "keras")
MODEL_GDRIVE_URL = os.environ.get("MODEL_GDRIVE_URL", "").strip()
_MODEL_FILENAME = "resnet50_finetuned_1791994962604.keras"
if MODEL_GDRIVE_URL:
    _DEFAULT_MODEL_PATH = (
        Path(os.environ.get("MODEL_CACHE_DIR", "/tmp/dermacheckerbd"))
        / _MODEL_FILENAME
    )
else:
    _DEFAULT_MODEL_PATH = BASE_DIR / "attached_assets" / _MODEL_FILENAME
ML_MODEL_PATH = os.environ.get(
    "ML_MODEL_PATH",
    str(_DEFAULT_MODEL_PATH),
)
ML_MODEL_INPUT_SIZE = int(os.environ.get("ML_MODEL_INPUT_SIZE", "224"))
ML_MODEL_CLASSES = os.environ.get(
    "ML_MODEL_CLASSES",
    "akiec,bcc,bkl,df,mel,nv,vasc",
).split(",")
ML_MODEL_RESAMPLE = os.environ.get("ML_MODEL_RESAMPLE", "BILINEAR")

# Seven-class FastAPI prediction API (used when ML_MODEL_BACKEND=api).
# Local dev:  http://127.0.0.1:8000  (FastAPI on port 8000, Django on 8001+)
# Production: set AI_API_URL to its base URL and AI_SKIN_API_URL to the
# complete skin/non-skin validation endpoint.
AI_API_URL = os.environ.get(
    "AI_API_URL",
    "" if not DEBUG else "http://127.0.0.1:8000",
).strip()
AI_SKIN_API_URL = os.environ.get("AI_SKIN_API_URL", "").strip()
AI_SKIN_API_PATH = (
    os.environ.get("AI_SKIN_API_PATH", "/api/check-skin").strip()
    or "/api/check-skin"
)
AI_SKIN_API_FILE_FIELD = os.environ.get(
    "AI_SKIN_API_FILE_FIELD", "file"
).strip() or "file"
if not DEBUG and ML_MODEL_BACKEND.lower() == "api":
    if not AI_API_URL:
        raise ImproperlyConfigured(
            "AI_API_URL must be set when ML_MODEL_BACKEND=api in production."
        )
    if not AI_SKIN_API_URL:
        raise ImproperlyConfigured(
            "AI_SKIN_API_URL must be set when ML_MODEL_BACKEND=api in production."
        )
# Optional bearer token if your FastAPI service requires authentication.
AI_API_TOKEN = os.environ.get("AI_API_TOKEN", "").strip()
# The skin-validation API can use a distinct token; otherwise share the
# seven-class API token for backward compatibility with existing deployments.
AI_SKIN_API_TOKEN = os.environ.get(
    "AI_SKIN_API_TOKEN", AI_API_TOKEN
).strip()
# Per-request timeout (seconds) for each ML API call.
AI_API_TIMEOUT = int(os.environ.get("AI_API_TIMEOUT", "120"))

# HAM10000 class -> full medical name mapping (used for display)
HAM10000_CLASS_NAMES = {
    "akiec": "Actinic Keratoses / Bowen's Disease",
    "bcc": "Basal Cell Carcinoma",
    "bkl": "Benign Keratosis-like Lesions",
    "df": "Dermatofibroma",
    "mel": "Melanoma",
    "nv": "Melanocytic Nevi",
    "vasc": "Vascular Lesions",
}
HAM10000_CLASS_CATEGORY = {
    "akiec": "pre malignant",
    "bcc": "malignant",
    "bkl": "benign",
    "df": "benign",
    "mel": "malignant",
    "nv": "benign",
    "vasc": "benign",
}

# Gemini chatbot
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")
# Tight timeout (8s) so a slow Gemini response triggers the cascade to
# Groq quickly instead of making the user wait 30 seconds.
GEMINI_TIMEOUT = float(os.environ.get("GEMINI_TIMEOUT", "8"))
CHATBOT_RATE_LIMIT = os.environ.get("CHATBOT_RATE_LIMIT", "10/m")  # 10 msgs/min/user
CHATBOT_SESSION_TTL = int(os.environ.get("CHATBOT_SESSION_TTL", "1800"))  # 30 min

# ---- Multi-Provider AI Fallback System ----
# Providers are tried in the order listed below. The first configured
# and not-on-cooldown provider that returns a successful reply wins.
# On a retryable failure (rate limit, quota, timeout, server error) the
# provider is cooled down for CHATBOT_PROVIDER_COOLDOWN_SECONDS and the
# next provider in the list is tried, so a failure or timeout cascades
# automatically. Default priority is Groq -> OpenRouter -> Gemini.
CHATBOT_PROVIDER_ORDER = [
    slug.strip() for slug in os.environ.get(
        "CHATBOT_PROVIDER_ORDER", "groq,openrouter,gemini"
    ).split(",") if slug.strip()
] or ["groq", "openrouter", "gemini"]
# Cooldown TTL applied to a provider after a retryable failure.
# Kept short (30s) so a transient blip doesn't block a provider for a
# full minute — Render free-tier users get fast recovery.
CHATBOT_PROVIDER_COOLDOWN_SECONDS = float(
    os.environ.get("CHATBOT_PROVIDER_COOLDOWN_SECONDS", "30")
)
# Hard ceiling on the TOTAL cascade time across all providers. If the
# cascade exceeds this many seconds (counting every provider attempt),
# it stops and returns the canned reply. Keeps the chatbot responsive
# even when every provider is slow. Set to 0 to disable the deadline.
CHATBOT_CASCADE_DEADLINE_SECONDS = float(
    os.environ.get("CHATBOT_CASCADE_DEADLINE_SECONDS", "15")
)

# Groq (secondary) — OpenAI-compatible Chat Completions API.
# Get a key from https://console.groq.com/keys
# Timeouts are intentionally tight (8s) so a slow provider never makes
# the chatbot feel unresponsive; the cascade falls through quickly.
#
# NOTE: `llama-3.3-70b-versatile` was deprecated on Groq's free/developer
# tier as of August 16, 2026. The current valid production models are:
#   - openai/gpt-oss-120b   (recommended replacement, $0.15/$0.60 per 1M)
#   - openai/gpt-oss-20b    (smaller, $0.075/$0.30 per 1M)
#   - llama-3.1-8b-instant  (small + fast, may still be on free tier)
# Verify at https://console.groq.com/docs/models before deploying.
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "").strip()
GROQ_MODEL = os.environ.get("GROQ_MODEL", "openai/gpt-oss-120b").strip()
GROQ_TIMEOUT = float(os.environ.get("GROQ_TIMEOUT", "8"))

# OpenRouter (tertiary) — OpenAI-compatible router over many models.
# Get a key from https://openrouter.ai/keys
#
# NOTE: `meta-llama/llama-3.1-8b-instruct:free` and most other `:free`
# models (DeepSeek R1, Llama 3.3 70B, Llama 4 Scout) were retired by
# OpenRouter in 2026. The current approach is either:
#   - Use "openrouter/free" which auto-routes to any available free model
#     (best for zero-cost deployments; limited to 20 RPM / 50-1000 RPD)
#   - Use a specific paid model like "deepseek/deepseek-chat-v3-0324"
#     or "meta-llama/llama-4-scout" (check https://openrouter.ai/models)
# Verify at https://openrouter.ai/models before deploying.
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "").strip()
OPENROUTER_MODEL = os.environ.get(
    "OPENROUTER_MODEL", "openrouter/free"
).strip()
OPENROUTER_TIMEOUT = float(os.environ.get("OPENROUTER_TIMEOUT", "12"))
# Optional identification headers recommended by OpenRouter.
# These are NOT secrets — they help OpenRouter rate-limit your account
# correctly and label your requests in their dashboard.
OPENROUTER_SITE_URL = os.environ.get("OPENROUTER_SITE_URL", "").strip()
OPENROUTER_SITE_NAME = os.environ.get("OPENROUTER_SITE_NAME", "DermaCheckerBD").strip()

# Cap on how many turns we persist server-side per user conversation.
CHATBOT_HISTORY_KEEP = int(os.environ.get("CHATBOT_HISTORY_KEEP", "40"))

# Max output tokens for a single chatbot reply. Lowered from the previous
# 1200 default to 800: still plenty for the 1–3 sentence general answers or
# a short medical paragraph with safety guidance, and faster end-to-end.
# Env-overridable so operators can tune without a code change.
CHATBOT_MAX_OUTPUT_TOKENS = int(
    os.environ.get("CHATBOT_MAX_OUTPUT_TOKENS", "800")
)

# Number of prior turns sent to the provider as conversation context.
# Kept small (last 6 = 3 user/model pairs) so the prompt stays short and
# cheap, which matters on the Render free tier.
CHATBOT_HISTORY_CONTEXT_TURNS = int(
    os.environ.get("CHATBOT_HISTORY_CONTEXT_TURNS", "6")
)

# During SSE streaming, if no chunk arrives within this many seconds the
# stream is aborted and the user sees a friendly error instead of a
# forever-spinning cursor.
CHATBOT_STREAM_INACTIVITY_TIMEOUT = float(
    os.environ.get("CHATBOT_STREAM_INACTIVITY_TIMEOUT", "20")
)

# When True, the chatbot view defers ChatUsageLog writes and
# ChatConversation persistence to run AFTER the HTTP response is sent
# (via transaction.on_commit). This keeps the chatbot reply path fast
# even when the database is under load. Default: True on Render / any
# production deployment; set to False for local dev if you want to
# inspect the writes synchronously.
CHATBOT_DEFER_PERSISTENCE = os.environ.get(
    "CHATBOT_DEFER_PERSISTENCE", "True"
).lower() in ("1", "true", "yes")

# Image quality thresholds (Smart Photo Guide)
IMG_MIN_DIMENSION = int(os.environ.get("IMG_MIN_DIMENSION", "200"))
IMG_MAX_DIMENSION = int(os.environ.get("IMG_MAX_DIMENSION", "4096"))
IMG_BLUR_THRESHOLD = float(os.environ.get("IMG_BLUR_THRESHOLD", "100.0"))  # Laplacian variance
IMG_BRIGHTNESS_MIN = int(os.environ.get("IMG_BRIGHTNESS_MIN", "40"))
IMG_BRIGHTNESS_MAX = int(os.environ.get("IMG_BRIGHTNESS_MAX", "220"))

# Reliability check transforms (comma-separated names)
RELIABILITY_TRANSFORMS = os.environ.get(
    "RELIABILITY_TRANSFORMS", "brightness_up,brightness_down,contrast_up,contrast_down,slight_rotation"
).split(",")

# Similar Case Explorer (modular; disabled by default)
SIMILAR_CASES_ENABLED = os.environ.get("SIMILAR_CASES_ENABLED", "False").lower() in ("1", "true", "yes")
SIMILAR_CASES_REFERENCE_DIR = os.environ.get(
    "SIMILAR_CASES_REFERENCE_DIR", str(BASE_DIR / "media" / "reference")
)

# Image retention (days). 0 = keep forever.
IMAGE_RETENTION_DAYS = int(os.environ.get("IMAGE_RETENTION_DAYS", "0"))

# ---- Geoapify Places API (Nearby Doctors & Hospitals feature) ----
# Get a key from https://myprojects.geoapify.com/. The key is read
# server-side only; it is NEVER exposed to the browser. Leave empty to
# disable the search endpoints (the page still renders, but every search
# returns a clean "API not configured" message instead of crashing).
GEOAPIFY_API_KEY = os.environ.get("GEOAPIFY_API_KEY", "").strip()
# Places API base URL. Override only if you have a private mirror.
GEOAPIFY_PLACES_URL = os.environ.get(
    "GEOAPIFY_PLACES_URL",
    "https://api.geoapify.com/v2/places",
)
# Geocoding API base URL (used to convert "Dhaka" -> lat/lon).
GEOAPIFY_GEOCODE_URL = os.environ.get(
    "GEOAPIFY_GEOCODE_URL",
    "https://api.geoapify.com/v1/geocode/search",
)
# Map tiles URL template (MapLibre GL JS vector tiles). The default uses
# Geoapify's OSM-based raster tiles which require the API key as a query
# parameter — that key is rendered into the page ONLY for the map style
# URL and is acceptable per Geoapify's terms because it is rate-limited
# per domain. For full key isolation, host your own tile server.
GEOAPIFY_MAP_TILES_URL = os.environ.get(
    "GEOAPIFY_MAP_TILES_URL",
    "https://maps.geoapify.com/v1/tile/osm-bright/{z}/{x}/{y}.png?apiKey={apiKey}",
)
# Default search radius (km) when the user does not pick one.
DOCTOR_SEARCH_RADIUS_KM = int(os.environ.get("DOCTOR_SEARCH_RADIUS_KM", "5"))
# Maximum results returned per search (Geoapify caps at 500 in one call;
# we use 20 to keep the page light).
DOCTOR_SEARCH_MAX_RESULTS = int(os.environ.get("DOCTOR_SEARCH_MAX_RESULTS", "20"))
# Per-request HTTP timeout (seconds) for both Places and Geocoding.
GEOAPIFY_TIMEOUT = int(os.environ.get("GEOAPIFY_TIMEOUT", "10"))
# Short-lived cache TTL (seconds). Avoids hammering Geoapify when a user
# clicks the same search twice. 300s = 5 minutes.
GEOAPIFY_CACHE_TTL = int(os.environ.get("GEOAPIFY_CACHE_TTL", "300"))

# Logging (privacy-conscious: do not log image content or PII)
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "[{asctime}] {levelname} {name}: {message}",
            "style": "{",
        },
    },
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
            "formatter": "verbose",
        },
    },
    "root": {"handlers": ["console"], "level": "INFO"},
    "loggers": {
        "django": {"handlers": ["console"], "level": "INFO", "propagate": False},
        "apps": {"handlers": ["console"], "level": "INFO", "propagate": False},
    },
}
