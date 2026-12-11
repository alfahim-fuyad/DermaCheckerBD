from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ("predictor", "0003_medical_review_and_patient_name"),
    ]

    operations = [
        migrations.AddField(
            model_name="predictionrecord",
            name="model_type",
            field=models.CharField(
                choices=[
                    ("dermoscopic", "Dermoscopic (HAM10000)"),
                    ("phone", "Phone Image (SkinDisNet)"),
                ],
                db_index=True,
                default="dermoscopic",
                max_length=16,
            ),
        ),
    ]
