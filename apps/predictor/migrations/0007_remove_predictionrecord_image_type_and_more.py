from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('predictor', '0006_dual_pipeline_fields'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='predictionrecord',
            name='image_type',
        ),
        migrations.RemoveField(
            model_name='predictionrecord',
            name='lesion_location',
        ),
        migrations.RemoveField(
            model_name='predictionrecord',
            name='model_name',
        ),
        migrations.RemoveField(
            model_name='predictionrecord',
            name='model_version',
        ),
        migrations.RemoveField(
            model_name='predictionrecord',
            name='patient_age',
        ),
        migrations.RemoveField(
            model_name='predictionrecord',
            name='patient_sex',
        ),
    ]
