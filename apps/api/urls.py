"""Mobile REST API URL routes (consumed by the Flutter app)."""
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views

app_name = "api"

urlpatterns = [
    # Auth
    path("auth/token/", obtain_auth_token, name="auth_token"),
    path("auth/signup/", views.signup_view, name="auth_signup"),
    path("auth/me/", views.me_view, name="auth_me"),
    path("auth/logout/", views.logout_view, name="auth_logout"),
    # Dashboard
    path("dashboard/", views.dashboard_view, name="dashboard"),
    # Predictions
    path("predictions/", views.prediction_history_view, name="prediction_history"),
    path("predictions/upload/", views.prediction_upload_view, name="prediction_upload"),
    path("predictions/clear/", views.prediction_clear_history_view, name="prediction_clear"),
    path("predictions/<str:reference_id>/", views.prediction_detail_view, name="prediction_detail"),
    path("predictions/<str:reference_id>/pdf/", views.prediction_pdf_view, name="prediction_pdf"),
    path("predictions/<str:reference_id>/delete/", views.prediction_delete_view, name="prediction_delete"),
    # Tracker
    path("tracker/", views.tracker_index_view, name="tracker_index"),
    path("tracker/<str:lesion_id>/", views.tracker_detail_view, name="tracker_detail"),
    path("tracker/<str:lesion_id>/photos/", views.tracker_add_photo_view, name="tracker_add_photo"),
    path("tracker/<str:lesion_id>/photos/<int:photo_id>/delete/", views.tracker_delete_photo_view, name="tracker_delete_photo"),
    path("tracker/<str:lesion_id>/pdf/", views.tracker_summary_pdf_view, name="lesion_pdf"),
    # Chatbot
    path("chat/faqs/", views.chatbot_faqs_view, name="chat_faqs"),
    path("chat/message/", views.chatbot_message_view, name="chat_message"),
    path("chat/history/", views.chatbot_history_view, name="chat_history"),
    path("chat/clear/", views.chatbot_clear_view, name="chat_clear"),
    # Doctor finder
    path("doctors/search/", views.doctor_search_view, name="doctor_search"),
    path("doctors/geocode/", views.doctor_geocode_view, name="doctor_geocode"),
    # Education
    path("education/", views.education_index_view, name="education_index"),
    path("education/classes/<str:code>/", views.education_class_detail_view, name="education_class"),
    path("education/articles/<str:slug>/", views.education_article_view, name="education_article"),
    # Misc
    path("classes/", views.classes_view, name="classes"),
    path("questionnaire/", views.questionnaire_view, name="questionnaire"),
]
