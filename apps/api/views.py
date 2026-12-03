"""Mobile REST API views.

These wrap the EXISTING services and business logic (prediction pipeline,
chatbot access contract, Geoapify doctor search) so the Flutter app and the
website share one backend, one database, and one AI workflow.
"""
from __future__ import annotations

import io
import json
import secrets
from datetime import timedelta
from pathlib import Path

from django.http import HttpRequest

from django.contrib.auth import authenticate
from django.core.files.base import ContentFile
from django.db.models import Count
from django.http import HttpResponse
from django.utils import timezone
from django.utils.text import get_valid_filename
import json
import logging

from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from apps.accounts.models import PatientProfile
from apps.api.serializers import (
    FollowUpPhotoSerializer,
    LesionRecordSerializer,
    PatientProfileSerializer,
    PredictionRecordSerializer,
    SignupSerializer,
    UserSerializer,
)
from apps.chatbot import views as chatbot_views
from apps.chatbot.faqs import (
    FAQS,
    find_faq_id_by_text,
    get_faq_answer,
    list_faqs,
)
from apps.chatbot.models import ChatConversation
from apps.common.services.ai_api import NonSkinImageError, validate_skin_image
from apps.common.services.geoapify import (
    GeoapifyError,
    geocode as geoapify_geocode,
    search_nearby as geoapify_search,
)
from apps.common.services.image_quality import ImageQualityService
from apps.common.services.pdf_report import PdfReportService
from apps.common.services.prediction import (
    InvalidImageError,
    ModelNotLoadedError,
    PredictionError,
    PredictionService,
    confidence_to_fraction,
)
from apps.common.services.reliability import ReliabilityService
from apps.common.services.wrong_input import WrongInputService
from apps.common.services._hydrate import hydrate
from apps.education.content import all_articles, all_classes, get_article, get_class_info
from apps.predictor.models import PredictionRecord
from apps.tracker.models import FollowUpPhoto, LesionRecord

logger = logging.getLogger(__name__)

ALLOWED_TYPES = {"image/jpeg", "image/png", "image/webp"}
MAX_BYTES = 10 * 1024 * 1024


def _error(code: str, message: str, status_code: int) -> Response:
    return Response({"error": code, "message": message}, status=status_code)


# --------------------------------------------------------------------------- #
# Auth
# --------------------------------------------------------------------------- #
class MobileAuthToken(ObtainAuthToken):
    """Username/password login -> {token, user}."""

    def post(self, request, *args, **kwargs):
        username = (request.data.get("username") or "").strip()
        password = request.data.get("password") or ""
        if not username or not password:
            return _error("missing_credentials", "Username and password are required.", 400)
        user = authenticate(request, username=username, password=password)
        if user is None:
            return _error("invalid_credentials", "Invalid username or password.", 400)
        token, _ = Token.objects.get_or_create(user=user)
        return Response({"token": token.key, "user": UserSerializer(user).data})


@api_view(["POST"])
@permission_classes([AllowAny])
def signup_view(request):
    serializer = SignupSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    token, _ = Token.objects.get_or_create(user=user)
    return Response({"token": token.key, "user": UserSerializer(user).data}, status=201)


@api_view(["GET", "PUT", "PATCH"])
@permission_classes([IsAuthenticated])
def me_view(request):
    if request.method in ("PUT", "PATCH"):
        serializer = UserSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
    return Response(UserSerializer(request.user).data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def logout_view(request):
    Token.objects.filter(user=request.user).delete()
    return Response({"detail": "logged out"})


# --------------------------------------------------------------------------- #
# Dashboard
# --------------------------------------------------------------------------- #
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def dashboard_view(request):
    user = request.user
    predictions = PredictionRecord.objects.filter(user=user)
    tracker = LesionRecord.objects.filter(user=user)

    today = timezone.now().date()
    daily_counts = []
    for offset in range(6, -1, -1):
        day = today - timedelta(days=offset)
        daily_counts.append({
            "date": day.isoformat(),
            "count": predictions.filter(created_at__date=day).count(),
        })

    counts_by_class = {
        row["predicted_class"]: row["n"]
        for row in predictions.values("predicted_class").annotate(n=Count("id"))
    }
    class_distribution = [
        {
            "code": meta["code"],
            "name": meta["name"],
            "category": meta["category"],
            "count": counts_by_class.get(meta["code"], 0),
        }
        for meta in PredictionService.class_metadata()
    ]

    recent_predictions = PredictionRecordSerializer(
        predictions.order_by("-created_at")[:5], many=True
    ).data

    return Response({
        "stats": {
            "total_predictions": predictions.count(),
            "tracked_lesions": tracker.count(),
            "reports_available": predictions.count(),
        },
        "daily_counts": daily_counts,
        "class_distribution": class_distribution,
        "recent_predictions": recent_predictions,
    })


# --------------------------------------------------------------------------- #
# Predictions
# --------------------------------------------------------------------------- #
class _ApiPredictionError(Exception):
    def __init__(self, code, message, status_code=400):
        super().__init__(message)
        self.code = code
        self.message = message
        self.status_code = status_code


def _run_prediction_pipeline(image_bytes, filename, content_type):
    """Shared skin validation + wrong-input + quality + reliability + predict.

    Mirrors apps.predictor.views._handle_upload so app and web behave identically.
    """
    try:
        validate_skin_image(image_bytes, filename=filename, content_type=content_type)
    except NonSkinImageError:
        raise _ApiPredictionError(
            "non_skin_image",
            "This image was classified as non-skin. Please upload a clear photo "
            "of a skin lesion to continue.",
        )
    except PredictionError:
        raise _ApiPredictionError(
            "validation_unavailable",
            "Image validation could not be completed. Please try again later.",
            status_code=503,
        )

    wrong_report, pil_image = WrongInputService.validate_bytes(image_bytes)
    if not wrong_report.is_valid_image or not pil_image:
        raise _ApiPredictionError("invalid_image", wrong_report.warning)

    try:
        quality_report = ImageQualityService.assess_pil(pil_image)
    except Exception:
        quality_report = None

    try:
        prediction = PredictionService.predict_pil(pil_image)
    except InvalidImageError as e:
        raise _ApiPredictionError("invalid_image", f"Could not process image: {e}")
    except ModelNotLoadedError as e:
        raise _ApiPredictionError("model_unavailable", f"Model is not loaded. {e}", status_code=503)
    except PredictionError:
        raise _ApiPredictionError(
            "prediction_failed",
            "Prediction could not be completed. Please try again later.",
            status_code=502,
        )

    try:
        reliability_report = ReliabilityService.assess_pil(pil_image)
    except Exception:
        reliability_report = None

    return {
        "prediction": prediction,
        "quality_report": quality_report.as_dict() if quality_report else {},
        "reliability_report": reliability_report.as_dict() if reliability_report else {},
        "wrong_input_report": wrong_report.as_dict(),
    }, pil_image


def _validate_upload(request):
    """Returns (image_bytes, filename, content_type) or raises _ApiPredictionError."""
    uploaded = request.FILES.get("image")
    if not uploaded:
        raise _ApiPredictionError("missing_image", "An image file is required.")
    if uploaded.content_type not in ALLOWED_TYPES:
        raise _ApiPredictionError(
            "unsupported_type",
            f"Unsupported file type. Use JPG, PNG, or WEBP (got {uploaded.content_type}).",
        )
    if uploaded.size > MAX_BYTES:
        raise _ApiPredictionError("file_too_large", "File too large. Maximum is 10 MB.")
    return uploaded.read(), uploaded.name, uploaded.content_type


def _save_pil_image(record, pil_image, original_name):
    buf = io.BytesIO()
    pil_image.convert("RGB").save(buf, format="JPEG", quality=92)
    safe_name = get_valid_filename(original_name.strip())[:100] or "patient"
    record.image.save(
        f"{safe_name}_{record.reference_id}.jpg",
        ContentFile(buf.getvalue()),
        save=False,
    )


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def prediction_upload_view(request):
    """Upload an image and run the existing prediction pipeline."""
    try:
        image_bytes, filename, content_type = _validate_upload(request)
        result, pil_image = _run_prediction_pipeline(image_bytes, filename, content_type)
    except _ApiPredictionError as e:
        return _error(e.code, e.message, e.status_code)

    image_name = (
        (request.data.get("image_name") or "").strip()
        or Path(filename).stem
        or "skin-image"
    )[:255]
    record = PredictionRecord(
        user=request.user,
        session_key="",
        reference_id=secrets.token_hex(8).upper(),
        image_name=image_name,
        predicted_class=result["prediction"].predicted_class,
        predicted_name=result["prediction"].predicted_name,
        category=result["prediction"].category,
        confidence=result["prediction"].confidence,
        probabilities=result["prediction"].probabilities,
        quality_report=result["quality_report"],
        reliability_report=result["reliability_report"],
        wrong_input_report=result["wrong_input_report"],
        backend=result["prediction"].backend,
    )
    _save_pil_image(record, pil_image, image_name)
    record.save()
    return Response(PredictionRecordSerializer(record).data, status=201)


def _get_owned_record(request, reference_id):
    record = PredictionRecord.objects.filter(reference_id=reference_id).first()
    if record is None:
        return None, _error("not_found", "Prediction record not found.", 404)
    if record.user is not None and record.user != request.user:
        return None, _error("forbidden", "This prediction record is private to its owner.", 403)
    if record.user is None and record.session_key:
        return None, _error("forbidden", "This anonymous record is scoped to a web session.", 403)
    return record, None


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def prediction_detail_view(request, reference_id):
    record, error = _get_owned_record(request, reference_id)
    if error:
        return error
    return Response(PredictionRecordSerializer(record).data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def prediction_pdf_view(request, reference_id):
    record, error = _get_owned_record(request, reference_id)
    if error:
        return error
    from apps.common.services.prediction import PredictionResult

    prediction = PredictionResult(
        predicted_class=record.predicted_class,
        predicted_name=record.predicted_name,
        category=record.category,
        confidence=confidence_to_fraction(record.confidence),
        probabilities=record.probabilities,
        backend=record.backend,
    )
    quality = hydrate(record.quality_report) if record.quality_report else None
    reliability = hydrate(record.reliability_report) if record.reliability_report else None
    wrong_input = hydrate(record.wrong_input_report) if record.wrong_input_report else None

    language = request.headers.get("Accept-Language", "en").lower()
    if language not in ("en", "bn"):
        language = "en"
    pdf_bytes = PdfReportService.build_prediction_report(
        reference_id=record.reference_id,
        prediction=prediction,
        quality=quality,
        reliability=reliability,
        wrong_input=wrong_input,
        language=language,
    )
    response = HttpResponse(pdf_bytes, content_type="application/pdf")
    response["Content-Disposition"] = f'attachment; filename="dermacheckerbd_{record.reference_id}.pdf"'
    return response


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def prediction_delete_view(request, reference_id):
    record, error = _get_owned_record(request, reference_id)
    if error:
        return error
    if record.user is None and not record.session_key:
        return _error("forbidden", "This anonymous record cannot be deleted.", 403)
    if record.image:
        record.image.delete(save=False)
    record.delete()
    return Response({"detail": "deleted"})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def prediction_clear_history_view(request):
    records = PredictionRecord.objects.filter(user=request.user)
    count = records.count()
    for record in records.only("id", "image").iterator():
        if record.image:
            record.image.delete(save=False)
    records.delete()
    return Response({"detail": "cleared", "count": count})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def prediction_history_view(request):
    qs = PredictionRecord.objects.filter(user=request.user).order_by("-created_at")

    q = (request.query_params.get("q") or "").strip()
    selected_class = (request.query_params.get("class") or "").strip().lower()
    since = (request.query_params.get("since") or "").strip()
    until = (request.query_params.get("until") or "").strip()

    if q:
        qs = qs.filter(
            Q(image_name__icontains=q)
            | Q(predicted_class__icontains=q)
            | Q(predicted_name__icontains=q)
            | Q(reference_id__icontains=q)
        )
    if selected_class:
        qs = qs.filter(predicted_class=selected_class)
    if since and parse_date(since):
        qs = qs.filter(created_at__date__gte=since)
    if until and parse_date(until):
        qs = qs.filter(created_at__date__lte=until)

    records = qs[:200]
    return Response({
        "count": qs.count(),
        "records": PredictionRecordSerializer(records, many=True).data,
        "class_filter_options": PredictionService.class_metadata(),
    })


# --------------------------------------------------------------------------- #
# Tracker
# --------------------------------------------------------------------------- #
@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def tracker_index_view(request):
    if request.method == "POST":
        label = (request.data.get("label") or "").strip() or "Untitled lesion"
        body_location = (request.data.get("body_location") or "").strip()
        notes = (request.data.get("notes") or "").strip()
        record = LesionRecord.objects.create(
            user=request.user,
            lesion_id=secrets.token_hex(6).upper(),
            label=label[:128],
            body_location=body_location[:64],
            notes=notes[:4000],
        )
        uploaded = request.FILES.get("image")
        if uploaded:
            if uploaded.content_type not in ALLOWED_TYPES:
                return _error("unsupported_type", "Unsupported image type.", 400)
            if uploaded.size > MAX_BYTES:
                return _error("file_too_large", "Image too large. Max 10 MB.", 400)
            _create_followup_photo(record, uploaded, request.data.get("note", ""), None)
        return Response(LesionRecordSerializer(record).data, status=201)

    records = LesionRecord.objects.filter(user=request.user).order_by("-created_at")
    return Response(LesionRecordSerializer(records, many=True).data)


def _create_followup_photo(record, uploaded, note, captured_at):
    raw = uploaded.read()
    wrong, pil = WrongInputService.validate_bytes(raw)
    if not wrong.is_valid_image or not pil:
        raise _ApiPredictionError("invalid_image", wrong.warning)
    buf = io.BytesIO()
    pil.convert("RGB").save(buf, format="JPEG", quality=90)
    safe = Path(uploaded.name).stem or "photo"
    photo = FollowUpPhoto.objects.create(
        lesion=record,
        captured_at=captured_at or record.created_at.date(),
        note=(note or "").strip()[:255],
        image=ContentFile(buf.getvalue(), name=f"{safe}.jpg"),
    )
    return photo


@api_view(["GET", "DELETE"])
@permission_classes([IsAuthenticated])
def tracker_detail_view(request, lesion_id):
    record = LesionRecord.objects.filter(lesion_id=lesion_id, user=request.user).first()
    if record is None:
        return _error("not_found", "Lesion record not found.", 404)
    if request.method == "DELETE":
        for photo in record.photos.all():
            if photo.image:
                photo.image.delete(save=False)
        record.delete()
        return Response({"detail": "deleted"})
    return Response(LesionRecordSerializer(record).data)


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def tracker_add_photo_view(request, lesion_id):
    record = LesionRecord.objects.filter(lesion_id=lesion_id, user=request.user).first()
    if record is None:
        return _error("not_found", "Lesion record not found.", 404)
    uploaded = request.FILES.get("image")
    if not uploaded:
        return _error("missing_image", "No image provided.", 400)
    if uploaded.content_type not in ALLOWED_TYPES:
        return _error("unsupported_type", "Unsupported image type.", 400)
    if uploaded.size > MAX_BYTES:
        return _error("file_too_large", "Image too large. Max 10 MB.", 400)
    captured_at = None
    raw_date = (request.data.get("captured_at") or "").strip()
    if raw_date:
        parsed = parse_date(raw_date)
        if parsed:
            captured_at = parsed
    try:
        photo = _create_followup_photo(record, uploaded, request.data.get("note", ""), captured_at)
    except _ApiPredictionError as e:
        return _error(e.code, e.message, e.status_code)
    return Response(FollowUpPhotoSerializer(photo).data, status=201)


@api_view(["DELETE"])
@permission_classes([IsAuthenticated])
def tracker_delete_photo_view(request, lesion_id, photo_id):
    record = LesionRecord.objects.filter(lesion_id=lesion_id, user=request.user).first()
    if record is None:
        return _error("not_found", "Lesion record not found.", 404)
    photo = FollowUpPhoto.objects.filter(lesion=record, id=photo_id).first()
    if photo is None:
        return _error("not_found", "Photo not found.", 404)
    if photo.image:
        photo.image.delete(save=False)
    photo.delete()
    return Response({"detail": "deleted"})


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def tracker_summary_pdf_view(request, lesion_id):
    """Stub returning 501 until a shared tracker PDF service exists.

    The web summary PDF is built in the view with reportlab primitives. To
    avoid duplicating that rendering, expose it to the app via a follow-up
    refactor; for now return 501 so the client can hide the button cleanly.
    """
    exists = LesionRecord.objects.filter(lesion_id=lesion_id, user=request.user).exists()
    if not exists:
        return _error("not_found", "Lesion record not found.", 404)
    return _error(
        "not_implemented",
        "Lesion PDF summary is not yet available in the mobile API.",
        501,
    )


# --------------------------------------------------------------------------- #
# Chatbot
# --------------------------------------------------------------------------- #
def _client_language(request, data=None):
    requested = data.get("language") if isinstance(data, dict) else None
    if requested in ("bn", "en"):
        return requested
    accept = (request.headers.get("Accept-Language") or "").lower()
    return "bn" if accept.startswith("bn") else "en"


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def chatbot_history_view(request):
    try:
        conversation = ChatConversation.objects.get(user=request.user)
    except ChatConversation.DoesNotExist:
        return Response({"messages": [], "truncated": False})
    from django.conf import settings as dj_settings

    keep = int(getattr(dj_settings, "CHATBOT_HISTORY_KEEP", 40))
    qs = conversation.messages.order_by("created_at", "id")
    messages_data = list(qs.values("role", "content", "provider", "model", "created_at"))
    truncated = len(messages_data) > keep
    for row in messages_data:
        row["created_at"] = row["created_at"].isoformat()
    return Response({"messages": messages_data[-keep:], "truncated": truncated})


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def chatbot_clear_view(request):
    try:
        conversation = ChatConversation.objects.get(user=request.user)
        conversation.messages.all().delete()
        conversation.save(update_fields=["updated_at"])
    except ChatConversation.DoesNotExist:
        pass
    return Response({"detail": "cleared"})


@api_view(["GET"])
@permission_classes([AllowAny])
def chatbot_faqs_view(request):
    language = _client_language(request)
    return Response({"faqs": list_faqs(language), "language": language})


@api_view(["POST"])
@permission_classes([AllowAny])
def chatbot_message_view(request):
    """Token-optional chat message.

    Anonymous (no token) users follow the web's FAQ-only contract. With a
    token the request.user is set by DRF auth and the full AI cascade runs.
    """
    data = request.data if isinstance(request.data, dict) else {}
    language = _client_language(request, data)

    raw_faq_id = data.get("faq_id")
    if isinstance(raw_faq_id, str) and raw_faq_id:
        faq_id = raw_faq_id.strip()[:32]
        if faq_id in {item["id"] for item in FAQS}:
            return Response({
                "reply": get_faq_answer(faq_id, language=language),
                "offline": True,
                "scope": "public",
                "authed": False,
                "faq_id": faq_id,
            })
        return Response({
            "reply": chatbot_views.CHATBOT_ERRORS[language]["anon_guidance"],
            "offline": True,
            "scope": "public",
            "authed": False,
            "faq_id": "",
            "faqs": list_faqs(language),
        })

    raw_text = data.get("message")
    text = raw_text.strip() if isinstance(raw_text, str) else ""
    if not text:
        return _error("empty_message", chatbot_views.CHATBOT_ERRORS[language]["empty"], 400)
    if len(text) > 600:
        return _error("message_too_long", chatbot_views.CHATBOT_ERRORS[language]["long"], 400)

    authenticated = request.user.is_authenticated
    if not authenticated:
        matched = find_faq_id_by_text(text, language=language)
        if matched:
            return Response({
                "reply": get_faq_answer(matched, language=language),
                "offline": True,
                "scope": "public",
                "authed": False,
                "faq_id": matched,
            })
        return Response({
            "reply": chatbot_views.CHATBOT_ERRORS[language]["anon_guidance"],
            "offline": True,
            "scope": "public",
            "authed": False,
            "faq_id": "",
            "faqs": list_faqs(language),
        })

    # Authenticated free-text: reuse the web view's AI cascade path via an
    # internal forwarded request (keeps one implementation of the cascade,
    # dashboard context and staff guards).
    forwarded = HttpRequest()
    forwarded.method = "POST"
    forwarded.user = request.user
    forwarded.META = {
        "HTTP_ACCEPT_LANGUAGE": language,
        "REMOTE_ADDR": request.META.get("REMOTE_ADDR", "127.0.0.1"),
    }
    try:
        forwarded._body = json.dumps(data).encode("utf-8")
    except (TypeError, ValueError):
        forwarded._body = b"{}"

    response = chatbot_views.message_view(forwarded)
    try:
        payload = json.loads(response.content.decode("utf-8"))
    except Exception:
        payload = {"reply": chatbot_views.CHATBOT_ERRORS[language]["unavailable"]}
    return Response(payload, status=response.status_code)


# --------------------------------------------------------------------------- #
# Doctor finder
# --------------------------------------------------------------------------- #
@api_view(["POST"])
@permission_classes([AllowAny])
def doctor_search_view(request):
    data = request.data if isinstance(request.data, dict) else {}
    lat = data.get("latitude")
    lon = data.get("longitude")
    if lat is None or lon is None:
        return _error("missing_coordinates", "Latitude and longitude are required.", 400)
    radius_km = data.get("radius_km") or 5
    derm_only = bool(data.get("dermatologists_only"))
    language = _client_language(request, data)
    try:
        result = geoapify_search(
            latitude=lat,
            longitude=lon,
            radius_km=radius_km,
            dermatologists_only=derm_only,
            language=language,
        )
    except GeoapifyError as exc:
        msg = str(exc)
        if "not configured" in msg:
            return _error("not_configured", msg, 503)
        if "out of the supported range" in msg or "Invalid" in msg or "must be one of" in msg:
            return _error("invalid_input", msg, 400)
        if "took too long" in msg or "busy" in msg:
            return _error("timeout", msg, 504)
        return _error("upstream_error", msg, 502)
    return Response(result)


@api_view(["POST"])
@permission_classes([AllowAny])
def doctor_geocode_view(request):
    data = request.data if isinstance(request.data, dict) else {}
    query = (data.get("query") or "").strip()
    if not query:
        return _error("missing_query", "Please enter a location to search.", 400)
    try:
        result = geoapify_geocode(query=query)
    except GeoapifyError as exc:
        msg = str(exc)
        if "not configured" in msg:
            return _error("not_configured", msg, 503)
        if "took too long" in msg or "busy" in msg:
            return _error("timeout", msg, 504)
        return _error("upstream_error", msg, 502)
    return Response(result)


# --------------------------------------------------------------------------- #
# Education
# --------------------------------------------------------------------------- #
@api_view(["GET"])
@permission_classes([AllowAny])
def education_index_view(request):
    language = _client_language(request)
    return Response({
        "classes": all_classes(),
        "articles": all_articles(),
        "language": language,
    })


@api_view(["GET"])
@permission_classes([AllowAny])
def education_class_detail_view(request, code):
    info = get_class_info((code or "").lower().strip())
    if info is None:
        return _error("not_found", "Unknown skin lesion class.", 404)
    return Response({"info": info})


@api_view(["GET"])
@permission_classes([AllowAny])
def education_article_view(request, slug):
    article = get_article((slug or "").strip().lower())
    if article is None:
        return _error("not_found", "Unknown article.", 404)
    return Response({"article": article})


# --------------------------------------------------------------------------- #
# Questionnaire (warning signs)
# --------------------------------------------------------------------------- #
@api_view(["POST"])
@permission_classes([AllowAny])
def questionnaire_view(request):
    from apps.questionnaire.questions import QUESTIONS, evaluate

    answers = {}
    for question in QUESTIONS:
        value = (request.data.get(question["id"], "") or "").strip().lower()
        if value in ("yes", "no", "unsure"):
            answers[question["id"]] = value
    language = _client_language(request)
    result = evaluate(answers, language=language)
    return Response({"questions": QUESTIONS, "answers": answers, "result": result})


# --------------------------------------------------------------------------- #
# Class metadata (used by the analyze screen)
# --------------------------------------------------------------------------- #
@api_view(["GET"])
@permission_classes([AllowAny])
def classes_view(request):
    return Response({"classes": PredictionService.class_metadata()})
