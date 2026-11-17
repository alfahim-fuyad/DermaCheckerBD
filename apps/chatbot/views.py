"""Multi-provider chatbot views.

SECURITY + ACCESS CONTRACT:
- POST /chatbot/message/  — Open to ALL users (anonymous and authenticated).
    * Anonymous users ONLY ever receive the 7 predefined FAQs (see
      ``apps.chatbot.faqs``). No AI provider is ever called for them.
    * Authenticated users get the full AI-powered chatbot via the
      multi-provider fallback cascade (Groq -> OpenRouter -> Gemini).
    * The 7 FAQ button clicks (``faq_id`` payload field) are available
      to ALL users — anonymous and authenticated — so the 7 Q&A support
      works for everyone.
- GET  /chatbot/history/   — Login required. Returns the persisted
                              server-side conversation for the user.
- POST /chatbot/clear/     — Login required. Clears the persisted
                              conversation.
- GET  /chatbot/providers/ — Login required. Returns provider health and
                              cooldown state (no API keys exposed).
- GET  /chatbot/usage/     — Staff only. Returns recent ChatUsageLog rows.

PAYLOAD CONTRACT (unchanged from the previous single-provider version
plus a new ``provider`` field for authenticated AI replies):
- ``reply``    – the reply text (HTML allowlisted client-side).
- ``offline``  – True when no provider is configured (informational).
- ``scope``    – "public" | "private" | "staff".
- ``authed``   – bool, mirrors request.user.is_authenticated.
- ``faq_id``   – present only for FAQ replies, identifies which FAQ
                 was answered. Empty string when the message was a
                 free-text query that did not match any FAQ.
- ``faqs``     – present only on the welcome / guidance response, the 7 FAQs
                 so the frontend can render the quick-reply buttons without
                 a second round trip.
- ``provider`` – present for authenticated AI replies: which provider
                 answered ("gemini" / "groq" / "openrouter" / "canned").
                 Empty string for FAQ replies.
"""
import json
import logging
import queue
import re
import threading
import time
from datetime import timedelta

from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse, StreamingHttpResponse
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST
from django_ratelimit.decorators import ratelimit

from apps.chatbot.faqs import (
    FAQS, find_faq_id_by_text, get_faq_answer, list_faqs,
)
from apps.chatbot.models import ChatConversation, ChatMessage, ChatUsageLog
from apps.common.services.ai_providers import FallbackChatService
from apps.common.services.gemini import GeminiService, GeminiMessage
from apps.common.services.prediction import PredictionService
from apps.predictor.models import PredictionRecord
from apps.tracker.models import LesionRecord

logger = logging.getLogger(__name__)

CHATBOT_ERRORS = {
    "bn": {
        "invalid": "অনুরোধের তথ্য সঠিক নয়।",
        "empty": "একটি প্রশ্ন লিখুন।",
        "long": "বার্তাটি অনেক বড় (সর্বোচ্চ ৬০০ অক্ষর)।",
        "unavailable": "দুঃখিত, এখন উত্তর তৈরি করা যাচ্ছে না। জরুরি সমস্যা হলে যোগ্য চিকিৎসকের পরামর্শ নিন।",
        "signin": "আপনার ব্যক্তিগত ড্যাশবোর্ডের তথ্য জানতে সাইন ইন করুন।",
        "staff_private": "আমি কোনো ব্যবহারকারীর নাম, ব্যক্তিগত রেকর্ড বা নির্দিষ্ট রোগীর ইতিহাস দেখাতে পারি না। আমি শুধু পরিচয়বিহীন সামগ্রিক সংখ্যা জানাতে পারি।",
        "anon_guidance": (
            "আমি অতিথি ব্যবহারকারীদের জন্য পূর্বনির্ধারিত ৭টি প্রশ্নের উত্তর দিতে পারি। "
            "নিচের বোতামগুলোর যেকোনো একটি ক্লিক করুন, অথবা বিস্তারিত ব্যক্তিগত উত্তরের জন্য "
            "সাইন ইন করুন।"
        ),
    },
    "en": {
        "invalid": "Invalid request body.",
        "empty": "Please type a question.",
        "long": "Your message is too long (max 600 characters).",
        "unavailable": "I'm sorry, I couldn't generate a reply right now. For urgent concerns, please contact a qualified healthcare professional.",
        "signin": "Please sign in to ask about your personal dashboard.",
        "staff_private": "I can't show usernames, private records, or an individual patient's history. I can only provide anonymized, site-wide totals.",
        "anon_guidance": (
            "I can answer 7 predefined questions for guests. Click one of the "
            "buttons below, or sign in for detailed personalized answers."
        ),
    },
}


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _preferred_language(request, data=None):
    requested = data.get("language") if isinstance(data, dict) else None
    if requested in ("bn", "en"):
        return requested
    return "bn" if request.COOKIES.get("derma_lang") == "bn" else "en"


def _json_response(data, status=200):
    response = JsonResponse(data, status=status)
    response["Cache-Control"] = "no-store"
    return response


def _account_dashboard_context(user):
    """Build a server-trusted dashboard and recent-history summary for one user."""
    predictions = PredictionRecord.objects.filter(user=user)
    counts = {
        row["predicted_class"]: row["count"]
        for row in predictions.values("predicted_class").annotate(count=Count("id"))
    }
    class_metadata = PredictionService.class_metadata()
    return {
        "total_predictions": predictions.count(),
        "tracked_lesions": LesionRecord.objects.filter(user=user).count(),
        "predictions_last_7_days": predictions.filter(
            created_at__gte=timezone.now() - timedelta(days=7)
        ).count(),
        "predictions_by_class": [
            {"code": item["code"], "name": item["name"], "count": counts.get(item["code"], 0)}
            for item in class_metadata
            if counts.get(item["code"], 0)
        ],
        "recent_predictions": [
            {
                "date": record.created_at.strftime("%Y-%m-%d"),
                "class": record.predicted_name,
                "code": record.predicted_class,
                "confidence_percent": round((record.confidence or 0.0) * 100, 1),
            }
            for record in predictions.order_by("-created_at")[:5]
        ],
        "recent_lesions": [
            {
                "date": record.created_at.strftime("%Y-%m-%d"),
                "label": record.label or "Unlabeled",
                "body_location": record.body_location or "Unspecified",
                "photo_count": record.photos.count(),
            }
            for record in LesionRecord.objects.filter(user=user).order_by("-created_at")[:5]
        ],
    }


def _staff_dashboard_context():
    """Return aggregate-only site metrics; never fetch names or individual records."""
    predictions = PredictionRecord.objects.all()
    status_counts = {
        row["review_status"]: row["count"]
        for row in predictions.values("review_status").annotate(count=Count("id"))
    }
    class_counts = {
        row["predicted_class"]: row["count"]
        for row in predictions.values("predicted_class").annotate(count=Count("id"))
    }
    return {
        "total_users": get_user_model().objects.count(),
        "total_predictions": predictions.count(),
        "tracked_lesions": LesionRecord.objects.count(),
        "predictions_last_7_days": predictions.filter(
            created_at__gte=timezone.now() - timedelta(days=7)
        ).count(),
        "predictions_last_30_days": predictions.filter(
            created_at__gte=timezone.now() - timedelta(days=30)
        ).count(),
        "predictions_by_class": [
            {"code": item["code"], "name": item["name"], "count": class_counts.get(item["code"], 0)}
            for item in PredictionService.class_metadata()
            if class_counts.get(item["code"], 0)
        ],
        "review_status_counts": {
            status: status_counts.get(status, 0)
            for status, _label in PredictionRecord.REVIEW_STATUS_CHOICES
        },
    }


def _build_history(raw_history):
    """Bound and normalize browser-supplied conversation history.

    Only the last ``CHATBOT_HISTORY_CONTEXT_TURNS`` (default 6 = 3
    user/model pairs) are kept, so the prompt sent to the provider stays
    short and cheap — important on the Render free tier where every
    request token adds latency and cost.
    """
    history = []
    if not isinstance(raw_history, list):
        return history
    context_turns = int(getattr(settings, "CHATBOT_HISTORY_CONTEXT_TURNS", 6) or 6)
    for item in raw_history[-context_turns:]:
        if not isinstance(item, dict):
            continue
        content = item.get("content")
        if not isinstance(content, str) or not content.strip():
            continue
        # The browser cannot add system/developer roles to a conversation.
        role = "model" if item.get("role") == "model" else "user"
        history.append(GeminiMessage(role=role, content=content[:600]))
    return history


def _is_personal_data_request(text):
    message = re.sub(r"\s+", " ", text.lower())
    phrases = (
        "my dashboard", "my prediction", "my history", "my tracker",
        "my lesion", "how many predictions do i", "how many lesions do i",
        "my recent", "my last", "my total", "how many do i have",
        "my profile", "my account", "my saved", "my record", "my email",
        "my phone", "my personal",
        "আমার ড্যাশবোর্ড", "আমার প্রেডিকশন", "আমার হিস্ট্রি",
        "আমার ট্র্যাকার", "আমার লেসন", "আমার তথ্য", "আমার প্রোফাইল",
        "আমার অ্যাকাউন্ট", "আমার ইমেইল", "আমার ফোন",
    )
    return any(phrase in message for phrase in phrases)


def _is_individual_record_request(text):
    message = re.sub(r"\s+", " ", text.lower())
    phrases = (
        "user history", "patient history", "user record", "patient record",
        "user dashboard", "patient dashboard", "user profile", "patient profile",
        "another user's", "another user’s", "other user's", "other user’s",
        "someone else's", "someone else’s", "history for",
        "history of a user", "history of the user", "history of this user",
        "history of a patient", "history of the patient",
        "records for", "records of a user", "records of the user",
        "records of a patient", "records of the patient",
        "dashboard for", "dashboard of",
        "profile for", "profile of", "prediction for", "predictions for",
        "private record", "private data", "individual history",
        "ব্যবহারকারীর ইতিহাস", "রোগীর ইতিহাস", "ব্যক্তিগত রেকর্ড",
    )
    return (
        any(phrase in message for phrase in phrases)
        or bool(re.search(
            r"\b[\w.-]+(?:'s|’s)\s+(?:history|dashboard|records?|predictions?)\b",
            message,
        ))
        or bool(re.search(
            r"\b(?:history|dashboard|records?|predictions?)\s+(?:for|of)\s+[A-Z][\w.-]*\b",
            text,
        ))
    )


def _is_staff_private_data_request(text):
    message = re.sub(r"\s+", " ", text.lower())
    phrases = (
        "username", "user name", "usernames", "names of users", "user names",
        "list users", "list all users", "show users", "who are the users",
        "patient name", "patient names", "email", "phone number", "phone numbers",
        "specific user", "individual user", "specific patient", "individual patient",
        "patient id", "user id", "record id", "reference id", "lesion id",
        "history for", "records for",
        "dashboard for", "dashboard of", "profile of", "personal data",
        "ব্যবহারকারীর নাম", "রোগীর নাম", "ইমেইল", "ফোন নম্বর",
        "নির্দিষ্ট ব্যবহারকারী", "নির্দিষ্ট রোগী", "ব্যক্তিগত তথ্য",
    )
    return any(phrase in message for phrase in phrases) or _is_individual_record_request(text)


def _is_staff_aggregate_request(text):
    message = text.lower()
    phrases = (
        "count", "how many", "total", "overall", "site-wide", "dashboard",
        "users", "accounts", "predictions", "history", "records",
        "প্রতিবেদন", "ড্যাশবোর্ড", "ব্যবহারকারী", "ইউজার",
        "প্রেডিকশন", "হিস্ট্রি", "কতটি", "মোট",
    )
    return any(phrase in message for phrase in phrases)


def _has_staff_chat_access(user):
    """Doctors with the queue permission and Django staff users may see aggregates."""
    return bool(
        user.is_authenticated
        and (
            user.is_staff
            or user.has_perm("predictor.view_medical_priority_queue")
        )
    )


def _faq_response(faq_id, language, *, authed_scope="public", authed=False):
    """Build the JSON response for a successful FAQ answer (any user)."""
    answer = get_faq_answer(faq_id, language=language)
    return _json_response({
        "reply": answer or CHATBOT_ERRORS[language]["unavailable"],
        "offline": True,  # FAQ answers are always canned/offline by design
        "scope": authed_scope,
        "authed": authed,
        "faq_id": faq_id,
    })


def _anon_guidance_response(language):
    """Anonymous free-text that did not match a FAQ: explain the limit.

    The response also carries the FAQ list so the frontend can render the
    quick-reply buttons without a second round trip.
    """
    return _json_response({
        "reply": CHATBOT_ERRORS[language]["anon_guidance"],
        "offline": True,
        "scope": "public",
        "authed": False,
        "faq_id": "",
        "faqs": list_faqs(language),
    })


# --------------------------------------------------------------------------- #
# Instant greeting short-circuit (no AI provider call)
# --------------------------------------------------------------------------- #
# Standalone greetings like "hi", "hello", "hey", "assalamu alaikum",
# "নমস্কার" get a one-line canned reply with ZERO provider latency. This is
# available to ALL users (anonymous and authenticated) and never touches
# Gemini/Groq/OpenRouter. The match is intentionally conservative: only a
# message that is ENTIRELY a greeting (after stripping punctuation) is
# treated as one, so "hi, what is melanoma?" is still routed normally.
_GREETING_TOKENS_EN = frozenset({
    "hi", "hello", "hey", "heya", "hiya", "howdy", "yo", "sup", "gm",
    "greetings", "hi there", "hello there", "hey there",
    "good morning", "good afternoon", "good evening", "good night",
    "greetings!", "greetings everyone",
})
_GREETING_TOKENS_BN = frozenset({
    "হাই", "হ্যালো", "হেই", "নমস্কার", "সালাম", "আসসালামু আলাইকুম",
    "শুভ সকাল", "শুভ অপরাহ্ন", "শুভ সন্ধ্যা", "শুভ রাত্রি",
})
_GREETING_TOKENS_MIXED = frozenset({
    "assalamu alaikum", "assalamualaikum", "assalamu alaikum!",
    "salam", "salaam", "salaam alaikum",
})

_GREETING_REPLIES = {
    "en": {
        "anon": (
            "Hi there! I'm the DermaCheckerBD assistant. I can answer 7 "
            "predefined questions for guests — tap a button below, or sign "
            "in for detailed personalized answers."
        ),
        "authed": (
            "Hi! I'm the DermaCheckerBD assistant. How can I help you today?"
        ),
    },
    "bn": {
        "anon": (
            "হ্যালো! আমি DermaCheckerBD সহকারী। অতিথি হিসেবে আমি ৭টি "
            "পূর্বনির্ধারিত প্রশ্নের উত্তর দিতে পারি — নিচের বোতাম ক্লিক করুন, "
            "অথবা বিস্তারিত উত্তরের জন্য সাইন ইন করুন।"
        ),
        "authed": (
            "হ্যালো! আমি DermaCheckerBD সহকারী। আজ আমি আপনাকে কীভাবে সাহায্য করতে পারি?"
        ),
    },
}


def _normalize_greeting(text):
    """Lowercase, collapse whitespace, strip common trailing punctuation."""
    s = re.sub(r"\s+", " ", (text or "").lower()).strip()
    return s.strip(".,!?;:~\"'()[]{}-–—…।\u0964\u0965")


def _match_greeting(text):
    """True when the entire message is a standalone greeting."""
    norm = _normalize_greeting(text)
    if not norm or len(norm) > 40:
        return False
    return (
        norm in _GREETING_TOKENS_EN
        or norm in _GREETING_TOKENS_BN
        or norm in _GREETING_TOKENS_MIXED
    )


def _greeting_reply(language, authenticated):
    """One-line greeting reply for the given language and auth state."""
    key = "authed" if authenticated else "anon"
    return _GREETING_REPLIES[language][key]


# --------------------------------------------------------------------------- #
# Main chat endpoint
# --------------------------------------------------------------------------- #
@require_POST
@ratelimit(key="ip", rate=settings.CHATBOT_RATE_LIMIT, block=True)
def message_view(request):
    """Accept a chatbot message and return a safe reply.

    Access contract:
        * Anonymous users: 7 FAQs only — never an AI provider call.
        * Authenticated users: full multi-provider AI cascade for free-text
          questions, OR a FAQ answer if they clicked a FAQ button.

    CSRF is enforced by CsrfViewMiddleware (the frontend sends X-CSRFToken
    on every POST).

    BACKWARD COMPATIBILITY NOTE:
    This view calls ``GeminiService.chat`` (the legacy entry point). In
    production, ``GeminiService.chat`` delegates internally to
    ``FallbackChatService.chat`` which performs the Gemini -> Groq ->
    OpenRouter cascade. Existing tests that patch
    ``apps.chatbot.views.GeminiService.chat`` continue to work because
    the patch replaces the wrapper and bypasses the cascade entirely.
    The winning provider is communicated back to this view via
    ``GeminiService.get_last_fallback_result()`` (thread-local).
    """
    data = None
    try:
        data = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        language = _preferred_language(request)
        return _json_response({"reply": CHATBOT_ERRORS[language]["invalid"]}, status=400)

    if not isinstance(data, dict):
        language = _preferred_language(request)
        return _json_response({"reply": CHATBOT_ERRORS[language]["invalid"]}, status=400)
    language = _preferred_language(request, data)

    authenticated = request.user.is_authenticated

    # ---------- FAQ button click path: available to ALL users ----------
    # When any user (anonymous or authenticated) clicks a FAQ quick-reply
    # button, the frontend sends ``faq_id`` directly. We return the canned
    # FAQ answer without calling any AI provider.
    raw_faq_id = data.get("faq_id")
    if isinstance(raw_faq_id, str) and raw_faq_id:
        faq_id = raw_faq_id.strip()[:32]
        if faq_id in {item["id"] for item in FAQS}:
            if authenticated:
                scope = "staff" if _has_staff_chat_access(request.user) else "private"
                return _faq_response(faq_id, language, authed_scope=scope, authed=True)
            return _faq_response(faq_id, language)
        # Unknown faq_id — surface the FAQ list so the UI can re-render.
        if authenticated:
            return _json_response({
                "reply": CHATBOT_ERRORS[language]["anon_guidance"],
                "offline": not FallbackChatService.is_any_configured(),
                "scope": "staff" if _has_staff_chat_access(request.user) else "private",
                "authed": True,
                "faq_id": "",
                "faqs": list_faqs(language),
            })
        return _anon_guidance_response(language)

    # Free-text message path.
    raw_text = data.get("message")
    text = raw_text.strip() if isinstance(raw_text, str) else ""
    if not text:
        return _json_response({"reply": CHATBOT_ERRORS[language]["empty"]}, status=400)
    if len(text) > 600:
        return _json_response({"reply": CHATBOT_ERRORS[language]["long"]}, status=400)

    # ---------- Instant greeting reply (NO AI provider call) ----------
    # A standalone "hi"/"hello"/"hey"/"নমস্কার" gets a one-line canned
    # reply with zero provider latency. Available to ALL users. Anonymous
    # greetings also carry the FAQ list so the quick-reply buttons render
    # without a second round trip.
    if _match_greeting(text):
        if authenticated:
            scope = "staff" if _has_staff_chat_access(request.user) else "private"
        else:
            scope = "public"
        payload = {
            "reply": _greeting_reply(language, authenticated),
            "offline": True,
            "scope": scope,
            "authed": authenticated,
            "faq_id": "",
            "provider": "",
        }
        if not authenticated:
            payload["faqs"] = list_faqs(language)
        return _json_response(payload)

    # ---------- Anonymous free-text path: FAQ-only, NO AI call ----------
    if not authenticated:
        # Try to match the typed question to one of the 7 FAQs.
        matched_faq_id = find_faq_id_by_text(text, language=language)
        if matched_faq_id:
            return _faq_response(matched_faq_id, language)

        # Personal-data questions are gently redirected to sign in.
        if _is_personal_data_request(text) or _is_individual_record_request(text):
            return _json_response({
                "reply": CHATBOT_ERRORS[language]["signin"],
                "offline": True,
                "scope": "public",
                "authed": False,
                "faq_id": "",
            })

        # Anything else: explain the FAQ-only limit. Still NO AI call.
        return _anon_guidance_response(language)

    # ---------- Authenticated free-text path: multi-provider AI cascade ----------
    history = _build_history(data.get("history"))
    staff_scope = _has_staff_chat_access(request.user)

    if staff_scope and _is_staff_private_data_request(text):
        return _json_response({
            "reply": CHATBOT_ERRORS[language]["staff_private"],
            "offline": not FallbackChatService.is_any_configured(),
            "scope": "staff",
            "authed": True,
            "provider": "",
        })
    if staff_scope:
        context = _staff_dashboard_context() if _is_staff_aggregate_request(text) else None
    elif _is_personal_data_request(text):
        context = _account_dashboard_context(request.user)
    else:
        context = None

    # Clear any stale thread-local result from a previous request so we
    # never report the wrong provider.
    GeminiService.clear_last_fallback_result()

    try:
        chat_kwargs = {
            "history": history,
            "user_message": text,
            "context": context,
            "language": language,
            "is_authenticated": True,
        }
        # Only send the added staff flag for staff requests. This keeps the
        # call compatible with workers that may still have the previous
        # chat-service signature loaded.
        if staff_scope:
            chat_kwargs["is_staff"] = True
        # GeminiService.chat delegates to FallbackChatService.chat in
        # production (the cascade). The user kwarg is optional and only
        # used for usage logging + conversation persistence.
        chat_kwargs["user"] = request.user
        reply = GeminiService.chat(**chat_kwargs)
    except TypeError as e:
        if staff_scope and "unexpected keyword argument 'is_staff'" in str(e):
            chat_kwargs.pop("is_staff", None)
            reply = GeminiService.chat(**chat_kwargs)
        else:
            logger.warning("GeminiService error: %s", e)
            reply = CHATBOT_ERRORS[language]["unavailable"]
    except Exception as e:
        logger.warning("GeminiService error: %s", e)
        reply = CHATBOT_ERRORS[language]["unavailable"]

    # Read back which provider actually answered (thread-local).
    last_result = GeminiService.get_last_fallback_result()
    provider = last_result.provider if last_result is not None else ""

    return _json_response({
        "reply": reply,
        "offline": not FallbackChatService.is_any_configured(),
        "scope": "staff" if staff_scope else "private",
        "authed": True,
        "provider": provider,
    })


# --------------------------------------------------------------------------- #
# Server-side conversation history (login required)
# --------------------------------------------------------------------------- #
@require_GET
@login_required
def history_view(request):
    """Return the authenticated user's persisted conversation turns."""
    try:
        conversation = ChatConversation.objects.get(user=request.user)
    except ChatConversation.DoesNotExist:
        return _json_response({"messages": [], "truncated": False})
    keep = int(getattr(settings, "CHATBOT_HISTORY_KEEP", 40))
    qs = conversation.messages.order_by("created_at", "id")
    messages = list(qs.values("role", "content", "provider", "model", "created_at"))
    truncated = len(messages) > keep
    for row in messages:
        row["created_at"] = row["created_at"].isoformat()
    return _json_response({
        "messages": messages[-keep:],
        "truncated": truncated,
    })


@require_POST
@login_required
def clear_view(request):
    """Clear the authenticated user's persisted conversation."""
    try:
        conversation = ChatConversation.objects.get(user=request.user)
        conversation.messages.all().delete()
        conversation.save(update_fields=["updated_at"])
    except ChatConversation.DoesNotExist:
        pass
    return _json_response({"cleared": True})


# --------------------------------------------------------------------------- #
# Provider health + usage views
# --------------------------------------------------------------------------- #
@require_GET
@login_required
def providers_view(request):
    """Return provider configuration and cooldown state.

    Available to any authenticated user; only the ``order`` and
    ``configured`` flags are exposed — no API keys.
    """
    providers = FallbackChatService.describe_providers()
    return _json_response({
        "order": [p["name"] for p in providers],
        "providers": providers,
        "any_configured": FallbackChatService.is_any_configured(),
    })


@require_GET
@login_required
def usage_view(request):
    """Return recent ChatUsageLog rows.

    Restricted to staff users (Django staff OR users with the medical
    queue permission). Non-staff get a 403.
    """
    if not _has_staff_chat_access(request.user):
        return _json_response(
            {"detail": "Staff access required."}, status=403,
        )
    try:
        limit = max(1, min(200, int(request.GET.get("limit", "50"))))
    except ValueError:
        limit = 50
    qs = ChatUsageLog.objects.select_related("user").order_by("-created_at")[:limit]
    rows = list(qs.values(
        "id", "provider", "model", "success", "error_code",
        "error_message", "latency_ms", "prompt_tokens",
        "completion_tokens", "created_at",
    ))
    for row in rows:
        row["created_at"] = row["created_at"].isoformat()
    # Per-provider success-rate summary over the last 100 attempts.
    summary = {}
    for provider in getattr(settings, "CHATBOT_PROVIDER_ORDER", []):
        recent = ChatUsageLog.objects.filter(provider=provider).order_by("-created_at")[:100]
        total = recent.count()
        ok = recent.filter(success=True).count()
        summary[provider] = {
            "recent_attempts": total,
            "recent_successes": ok,
            "success_rate": round(ok / total, 3) if total else None,
        }
    return _json_response({"recent": rows, "summary": summary})


# --------------------------------------------------------------------------- #
# Staff-only diagnostic endpoint: live-test each provider
# --------------------------------------------------------------------------- #
@require_GET
@login_required
def diagnose_view(request):
    """Live-test each AI provider with a tiny prompt and return the result.

    Restricted to staff users. Useful for diagnosing "chatbot takes very
    long / RAM limit crossed" issues — the response shows exactly which
    provider is failing and the full error message from the provider.

    Example response::

        {
          "results": [
            {
              "provider": "gemini",
              "model": "gemini-2.0-flash",
              "configured": true,
              "status": "ok",
              "latency_ms": 1200,
              "reply": "hello",
              "error_code": "",
              "error_message": ""
            },
            {
              "provider": "groq",
              "model": "llama-3.3-70b-versatile",
              "configured": true,
              "status": "fail",
              "latency_ms": 350,
              "reply": "",
              "error_code": "model_not_found",
              "error_message": "404 model not found from provider: ..."
            }
          ],
          "summary": {"ok": 1, "fail": 1, "skip": 1}
        }
    """
    if not _has_staff_chat_access(request.user):
        return _json_response(
            {"detail": "Staff access required."}, status=403,
        )

    import time as _time
    from apps.common.services.ai_providers import (
        ProviderError, ProviderUnavailableError,
        PROVIDER_REGISTRY,
    )

    prompt = request.GET.get("prompt", "Reply with the single word: hello")[:200]
    system_prompt = "You are a test assistant. Reply briefly."
    results = []
    order = list(getattr(settings, "CHATBOT_PROVIDER_ORDER", ["groq", "openrouter", "gemini"]))

    for slug in order:
        provider_cls = PROVIDER_REGISTRY.get(slug)
        if not provider_cls:
            results.append({
                "provider": slug,
                "model": "",
                "configured": False,
                "status": "skip",
                "latency_ms": 0,
                "reply": "",
                "error_code": "unknown_provider",
                "error_message": f"Unknown provider slug: {slug}",
            })
            continue

        configured = provider_cls.is_configured()
        if not configured:
            results.append({
                "provider": slug,
                "model": provider_cls._model(),
                "configured": False,
                "status": "skip",
                "latency_ms": 0,
                "reply": "",
                "error_code": "not_configured",
                "error_message": "No API key set or SDK unavailable",
            })
            continue

        started = _time.monotonic()
        try:
            result = provider_cls.chat(
                system_prompt=system_prompt,
                history=[],
                user_message=prompt,
                temperature=0.0,
                max_output_tokens=50,
                language="en",
            )
            elapsed = int((_time.monotonic() - started) * 1000)
            results.append({
                "provider": slug,
                "model": result.model,
                "configured": True,
                "status": "ok",
                "latency_ms": elapsed,
                "reply": result.text[:200],
                "error_code": "",
                "error_message": "",
                "prompt_tokens": result.prompt_tokens,
                "completion_tokens": result.completion_tokens,
            })
        except ProviderUnavailableError as e:
            elapsed = int((_time.monotonic() - started) * 1000)
            results.append({
                "provider": slug,
                "model": provider_cls._model(),
                "configured": False,
                "status": "skip",
                "latency_ms": elapsed,
                "reply": "",
                "error_code": "not_configured",
                "error_message": str(e)[:300],
            })
        except ProviderError as e:
            elapsed = int((_time.monotonic() - started) * 1000)
            results.append({
                "provider": slug,
                "model": provider_cls._model(),
                "configured": True,
                "status": "fail",
                "latency_ms": elapsed,
                "reply": "",
                "error_code": e.code,
                "error_message": str(e)[:400],
                "status_code": e.status_code,
                "retryable": e.retryable,
            })
        except Exception as e:
            elapsed = int((_time.monotonic() - started) * 1000)
            results.append({
                "provider": slug,
                "model": provider_cls._model(),
                "configured": True,
                "status": "fail",
                "latency_ms": elapsed,
                "reply": "",
                "error_code": "unexpected_error",
                "error_message": f"{type(e).__name__}: {e}"[:400],
            })

    summary = {
        "ok": sum(1 for r in results if r["status"] == "ok"),
        "fail": sum(1 for r in results if r["status"] == "fail"),
        "skip": sum(1 for r in results if r["status"] == "skip"),
    }
    return _json_response({"results": results, "summary": summary})


# --------------------------------------------------------------------------- #
# Real-time streaming endpoint (Server-Sent Events)
# --------------------------------------------------------------------------- #
# POST /chatbot/message/stream/  — Same access contract as ``message_view``,
# but the reply is streamed to the browser as SSE chunks so the user sees
# generated text progressively instead of waiting for the full reply.
#
# The existing JSON endpoint ``/chatbot/message/`` is UNCHANGED and remains
# the canonical contract; this streaming endpoint is additive. The frontend
# prefers streaming and falls back to the JSON endpoint when SSE is not
# available or the connection fails before the first chunk.
#
# SSE event format (each event is ``data: <json>\n\n``):
#   {"type":"start", "scope":..., "authed":..., "provider":..., ...}
#   {"type":"delta", "text":"..."}    — one per generated text fragment
#   {"type":"done",  "provider":"..."} — terminal success
#   {"type":"error", "message":"..."} — terminal failure
#
# Non-AI paths (FAQ clicks, greetings, anonymous guidance, personal-data
# redirects, staff-private refusals) emit a single ``delta`` + ``done`` so
# the frontend treats them uniformly. Authenticated free-text follows the
# configured provider priority (default Groq -> OpenRouter -> Gemini).
# When Gemini is the first available provider, its reply is streamed
# token-by-token via ``GeminiProvider.stream_chat``; otherwise the cascade
# (FallbackChatService) is used as a non-streaming fallback and its reply
# is emitted as one ``delta``. If Gemini errors before the first chunk,
# the cascade is tried so a failure/timeout cascades to the next provider.

def _sse_event(payload):
    """Serialize a dict as a single Server-Sent Event ``data:`` line."""
    return "data: " + json.dumps(payload, ensure_ascii=False) + "\n\n"


def _stream_gemini_with_timeout(
    system_prompt, history, user_message, language, max_output_tokens,
    inactivity_timeout,
):
    """Yield (kind, payload) tuples from Gemini's streaming API.

    Runs ``GeminiProvider.stream_chat`` in a background worker thread and
    pulls chunks through a ``queue.Queue`` with a per-chunk inactivity
    timeout, so a stalled Gemini connection cannot hold the SSE stream
    open forever.

    Yields:
        ("delta", text)       — a non-empty text fragment
        ("done", None)        — stream completed normally
        ("error_unavailable", message) — Gemini not configured (before any chunk)
        ("error_provider", message)    — retryable provider error
        ("error", message)             — any other failure
    """
    from apps.common.services.ai_providers.gemini_provider import GeminiProvider

    q: "queue.Queue" = queue.Queue()
    SENTINEL = object()

    def _worker():
        try:
            for chunk in GeminiProvider.stream_chat(
                system_prompt=system_prompt,
                history=history,
                user_message=user_message,
                max_output_tokens=max_output_tokens,
                language=language,
            ):
                if chunk:
                    q.put(("delta", chunk))
        except Exception as e:  # noqa: BLE001 - classified below
            from apps.common.services.ai_providers.base import (
                ProviderError, ProviderUnavailableError,
            )
            if isinstance(e, ProviderUnavailableError):
                q.put(("error_unavailable", str(e)))
            elif isinstance(e, ProviderError):
                q.put(("error_provider", str(e)))
            else:
                q.put(("error", f"{type(e).__name__}: {e}"))
        finally:
            q.put(SENTINEL)

    worker = threading.Thread(
        target=_worker, daemon=True, name="gemini-stream-worker"
    )
    worker.start()

    while True:
        try:
            item = q.get(timeout=inactivity_timeout)
        except queue.Empty:
            yield ("error", "Stream timed out — no data received in time.")
            return
        if item is SENTINEL:
            yield ("done", None)
            return
        yield item


@require_POST
@ratelimit(key="ip", rate=settings.CHATBOT_RATE_LIMIT, block=True)
def message_stream_view(request):
    """Stream a chatbot reply as Server-Sent Events.

    Access contract mirrors :func:`message_view` exactly; only the
    transport differs (SSE instead of a single JSON payload). See the
    module docstring at the top of this section for the event format.
    """
    # Parse everything up front — the generator must not touch the
    # request stream after the StreamingHttpResponse is returned.
    try:
        data = json.loads(request.body.decode("utf-8"))
    except (ValueError, UnicodeDecodeError):
        data = None
    if not isinstance(data, dict):
        data = {}
    language = _preferred_language(request, data)
    authenticated = request.user.is_authenticated

    # ---- Resolve the reply plan up front (no request.stream access later) ----
    plan_kind = "canned"
    plan = {
        "reply": "",
        "scope": "public",
        "authed": authenticated,
        "faq_id": "",
        "provider": "",
        "offline": True,
        "faqs": None,
    }

    raw_faq_id = data.get("faq_id")
    if isinstance(raw_faq_id, str) and raw_faq_id:
        faq_id = raw_faq_id.strip()[:32]
        if faq_id in {item["id"] for item in FAQS}:
            plan["reply"] = get_faq_answer(faq_id, language=language) or CHATBOT_ERRORS[language]["unavailable"]
            plan["faq_id"] = faq_id
            plan["offline"] = True
            if authenticated:
                plan["scope"] = "staff" if _has_staff_chat_access(request.user) else "private"
        else:
            # Unknown faq_id — surface the FAQ list so the UI re-renders.
            plan["reply"] = CHATBOT_ERRORS[language]["anon_guidance"]
            plan["offline"] = not FallbackChatService.is_any_configured()
            plan["faqs"] = list_faqs(language)
            if authenticated:
                plan["scope"] = "staff" if _has_staff_chat_access(request.user) else "private"
    else:
        raw_text = data.get("message")
        text = raw_text.strip() if isinstance(raw_text, str) else ""
        if not text:
            plan["reply"] = CHATBOT_ERRORS[language]["empty"]
            plan["scope"] = "public"
        elif len(text) > 600:
            plan["reply"] = CHATBOT_ERRORS[language]["long"]
            plan["scope"] = "public"
        elif _match_greeting(text):
            plan["reply"] = _greeting_reply(language, authenticated)
            plan["offline"] = True
            if authenticated:
                plan["scope"] = "staff" if _has_staff_chat_access(request.user) else "private"
            else:
                plan["faqs"] = list_faqs(language)
        elif not authenticated:
            matched_faq_id = find_faq_id_by_text(text, language=language)
            if matched_faq_id:
                plan["reply"] = get_faq_answer(matched_faq_id, language=language) or CHATBOT_ERRORS[language]["unavailable"]
                plan["faq_id"] = matched_faq_id
            elif _is_personal_data_request(text) or _is_individual_record_request(text):
                plan["reply"] = CHATBOT_ERRORS[language]["signin"]
            else:
                plan["reply"] = CHATBOT_ERRORS[language]["anon_guidance"]
                plan["faqs"] = list_faqs(language)
        else:
            # Authenticated free-text → AI path (streamed).
            history = _build_history(data.get("history"))
            staff_scope = _has_staff_chat_access(request.user)
            if staff_scope and _is_staff_private_data_request(text):
                plan["reply"] = CHATBOT_ERRORS[language]["staff_private"]
                plan["offline"] = not FallbackChatService.is_any_configured()
                plan["scope"] = "staff"
            else:
                plan_kind = "ai_stream"
                plan = {
                    "text": text,
                    "history": history,
                    "language": language,
                    "staff_scope": staff_scope,
                    "user": request.user,
                    "scope": "staff" if staff_scope else "private",
                    "authed": True,
                }

    inactivity_timeout = float(
        getattr(settings, "CHATBOT_STREAM_INACTIVITY_TIMEOUT", 20) or 20
    )

    def event_stream():
        if plan_kind == "canned":
            yield _sse_event({
                "type": "start",
                "scope": plan.get("scope", "public"),
                "authed": plan.get("authed", False),
                "provider": plan.get("provider", ""),
                "faq_id": plan.get("faq_id", ""),
                "offline": plan.get("offline", True),
                "has_faqs": bool(plan.get("faqs")),
            })
            if plan.get("reply"):
                yield _sse_event({"type": "delta", "text": plan["reply"]})
            if plan.get("faqs"):
                yield _sse_event({"type": "faqs", "faqs": plan["faqs"]})
            yield _sse_event({"type": "done", "provider": plan.get("provider", "")})
            return

        # ---- ai_stream path ----
        from apps.common.services.ai_providers import (
            ChatMessage as ProviderChatMessage,
            FallbackChatService,
            PROVIDER_REGISTRY,
        )
        from apps.common.services.ai_providers.cooldown import CooldownTracker
        from apps.common.services.ai_providers.gemini_provider import GeminiProvider
        from apps.common.services.ai_providers.base import ProviderUnavailableError

        text = plan["text"]
        language = plan["language"]
        staff_scope = plan["staff_scope"]
        user = plan["user"]
        provider_history = [
            ProviderChatMessage(role=m.role, content=m.content) for m in plan["history"]
        ]

        # Honor CHATBOT_PROVIDER_ORDER (default Groq -> OpenRouter -> Gemini).
        # Only stream token-by-token from Gemini when Gemini is the FIRST
        # configured, non-cooldown provider in the order — i.e. when Groq and
        # OpenRouter are both unavailable. When Groq or OpenRouter is primary,
        # delegate to the cascade (FallbackChatService.chat) so the priority
        # order is respected and a failure/timeout cascades to the next
        # provider. If every provider is unavailable, the cascade returns the
        # localized "AI services are temporarily unavailable" canned reply.
        order = list(getattr(
            settings, "CHATBOT_PROVIDER_ORDER", ["groq", "openrouter", "gemini"]
        ))
        primary_slug = None
        for _slug in order:
            _pc = PROVIDER_REGISTRY.get(_slug)
            if _pc and _pc.is_configured() and CooldownTracker.get(_slug) is None:
                primary_slug = _slug
                break
        gemini_ready = (primary_slug == "gemini")

        yield _sse_event({
            "type": "start",
            "scope": plan["scope"],
            "authed": True,
            "provider": "gemini" if gemini_ready else "",
            "faq_id": "",
            "offline": not FallbackChatService.is_any_configured(),
            "has_faqs": False,
        })

        if not gemini_ready:
            # Non-streaming cascade fallback (Gemini on cooldown/unconfigured).
            try:
                result = FallbackChatService.chat(
                    history=provider_history,
                    user_message=text,
                    context=None,
                    language=language,
                    is_authenticated=True,
                    is_staff=staff_scope,
                    user=user,
                )
            except Exception as e:  # noqa: BLE001
                logger.warning("Stream cascade fallback failed: %s", e)
                yield _sse_event({
                    "type": "error",
                    "message": CHATBOT_ERRORS[language]["unavailable"],
                })
                return
            if result.text:
                yield _sse_event({"type": "delta", "text": result.text})
            yield _sse_event({"type": "done", "provider": result.provider})
            return

        # Build the system prompt via the existing helper (preserves safety
        # contract + staff/account scoping).
        system_prompt = FallbackChatService._build_system_prompt(
            context=None,
            language=language,
            is_authenticated=True,
            is_staff=staff_scope,
        )
        max_tokens = int(getattr(settings, "CHATBOT_MAX_OUTPUT_TOKENS", 800) or 800)

        started = time.monotonic()
        parts = []
        has_streamed_any = False
        provider_error = None

        for kind, payload in _stream_gemini_with_timeout(
            system_prompt, provider_history, text, language,
            max_tokens, inactivity_timeout,
        ):
            if kind == "delta":
                has_streamed_any = True
                parts.append(payload)
                yield _sse_event({"type": "delta", "text": payload})
            elif kind == "done":
                full_text = "".join(parts).strip()
                latency_ms = int((time.monotonic() - started) * 1000)
                # Persist + log (deferred via transaction.on_commit inside).
                try:
                    FallbackChatService._persist_turn(
                        user=user,
                        history=provider_history,
                        user_message=text,
                        reply=full_text,
                        provider="gemini",
                        model=GeminiProvider._model(),
                        is_authenticated=True,
                    )
                    FallbackChatService._log_usage(
                        user=user,
                        provider="gemini",
                        model=GeminiProvider._model(),
                        success=True,
                        error_code="",
                        error_message="",
                        latency_ms=latency_ms,
                    )
                except Exception:  # pragma: no cover - persistence never breaks chat
                    logger.warning("Could not persist streamed turn", exc_info=True)
                yield _sse_event({"type": "done", "provider": "gemini"})
                return
            else:
                # error / error_unavailable / error_provider
                provider_error = payload
                logger.warning(
                    "Gemini stream error (%s): %s", kind, str(payload)[:300]
                )
                if has_streamed_any:
                    # Partial text already shown — surface the error and stop.
                    yield _sse_event({
                        "type": "error",
                        "message": CHATBOT_ERRORS[language]["unavailable"],
                    })
                    return
                break

        # Gemini errored BEFORE any chunk — cool it down and fall back to
        # the non-streaming cascade so the user still gets an answer.
        if provider_error is not None:
            try:
                CooldownTracker.set("gemini", "stream_error")
            except Exception:  # pragma: no cover
                pass
            try:
                result = FallbackChatService.chat(
                    history=provider_history,
                    user_message=text,
                    context=None,
                    language=language,
                    is_authenticated=True,
                    is_staff=staff_scope,
                    user=user,
                )
            except Exception as e:  # noqa: BLE001
                logger.warning("Stream cascade fallback failed: %s", e)
                yield _sse_event({
                    "type": "error",
                    "message": CHATBOT_ERRORS[language]["unavailable"],
                })
                return
            if result.text:
                yield _sse_event({"type": "delta", "text": result.text})
            yield _sse_event({"type": "done", "provider": result.provider})

    response = StreamingHttpResponse(
        event_stream(), content_type="text/event-stream",
    )
    # Disable proxy/browser buffering so chunks flush immediately.
    response["Cache-Control"] = "no-cache"
    response["X-Accel-Buffering"] = "no"
    response["Connection"] = "keep-alive"
    return response
