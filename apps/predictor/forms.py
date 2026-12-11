"""Forms for the predictor app."""
from django import forms


class ImageUploadForm(forms.Form):
    """Single-image upload form. The actual validation is done in the view
    (file-type, file-size, integrity) because Django forms don't natively
    cover all our checks."""
    image_name = forms.CharField(
        label="Image name",
        max_length=255,
        required=False,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "autocomplete": "off",
            "placeholder": "Enter an image name",
        }),
    )
    image = forms.FileField(
        label="Skin lesion image",
        help_text="JPG, PNG, or WEBP. Max 10 MB.",
        widget=forms.ClearableFileInput(attrs={
            "accept": "image/jpeg,image/png,image/webp",
            "class": "form-control",
            "id": "id_image_file",
        }),
    )

