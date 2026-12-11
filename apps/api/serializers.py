"""Serializers for the mobile REST API."""
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from apps.accounts.models import PatientProfile
from apps.predictor.models import PredictionRecord
from apps.tracker.models import FollowUpPhoto, LesionRecord


class PatientProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientProfile
        fields = ("phone", "sex", "age", "location")


class UserSerializer(serializers.ModelSerializer):
    profile = PatientProfileSerializer(required=False)

    class Meta:
        model = get_user_model()
        fields = ("id", "username", "email", "first_name", "last_name", "profile")

    def update(self, instance, validated_data):
        profile_data = validated_data.pop("profile", None)
        name = self.initial_data.get("name", "")
        if isinstance(name, str) and name.strip():
            parts = name.strip().split(maxsplit=1)
            instance.first_name = parts[0]
            instance.last_name = parts[1] if len(parts) > 1 else ""
        instance = super().update(instance, validated_data)
        if profile_data is not None:
            profile, _ = PatientProfile.objects.get_or_create(user=instance)
            profile_serializer = PatientProfileSerializer(
                profile, data=profile_data, partial=True
            )
            profile_serializer.is_valid(raise_exception=True)
            profile_serializer.save()
        return instance


class SignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True, validators=[validate_password]
    )
    profile = PatientProfileSerializer(required=False)

    class Meta:
        model = get_user_model()
        fields = ("username", "password", "profile")

    def create(self, validated_data):
        profile_data = validated_data.pop("profile", None)
        user = get_user_model().objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )
        if profile_data is not None:
            profile_serializer = PatientProfileSerializer(data=profile_data)
            profile_serializer.is_valid(raise_exception=True)
            PatientProfile.objects.create(user=user, **profile_serializer.validated_data)
        return user


class PredictionRecordSerializer(serializers.ModelSerializer):
    confidence_percent = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()
    pdf_url = serializers.SerializerMethodField()

    class Meta:
        model = PredictionRecord
        fields = (
            "reference_id", "image_name", "patient_name",
            "predicted_class", "predicted_name", "category", "confidence",
            "confidence_percent", "probabilities", "backend",
            "quality_report", "reliability_report", "wrong_input_report",
            "review_status", "review_date", "image_url", "pdf_url",
            "created_at",
        )

    def get_confidence_percent(self, obj) -> float:
        from apps.common.services.prediction import confidence_to_fraction
        return round(confidence_to_fraction(obj.confidence) * 100, 2)

    def get_image_url(self, obj) -> str:
        try:
            return obj.image.url
        except (ValueError, AttributeError):
            return ""

    def get_pdf_url(self, obj) -> str:
        from django.urls import reverse
        return reverse("api:prediction_pdf", args=[obj.reference_id])


class FollowUpPhotoSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = FollowUpPhoto
        fields = ("id", "image_url", "captured_at", "note", "created_at")

    def get_image_url(self, obj) -> str:
        try:
            return obj.image.url
        except (ValueError, AttributeError):
            return ""


class LesionRecordSerializer(serializers.ModelSerializer):
    photos = FollowUpPhotoSerializer(many=True, read_only=True)
    photo_count = serializers.IntegerField(source="photos.count", read_only=True)
    pdf_url = serializers.SerializerMethodField()

    class Meta:
        model = LesionRecord
        fields = (
            "lesion_id", "label", "body_location", "notes",
            "photo_count", "photos", "pdf_url",
            "created_at", "updated_at",
        )

    def get_pdf_url(self, obj) -> str:
        from django.urls import reverse
        return reverse("api:lesion_pdf", args=[obj.lesion_id])
