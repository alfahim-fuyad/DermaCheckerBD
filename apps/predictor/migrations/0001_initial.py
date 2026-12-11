import apps.predictor.models
import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models

class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='PredictionRecord',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('reference_id', models.CharField(db_index=True, max_length=32, unique=True)),
                ('image', models.ImageField(max_length=255, upload_to=apps.predictor.models.prediction_image_path)),
                ('image_name', models.CharField(default='', max_length=255)),
                ('predicted_class', models.CharField(max_length=32)),
                ('predicted_name', models.CharField(max_length=128)),
                ('category', models.CharField(max_length=32)),
                ('confidence', models.FloatField()),
                ('probabilities', models.JSONField(default=dict)),
                ('quality_report', models.JSONField(blank=True, default=dict)),
                ('reliability_report', models.JSONField(blank=True, default=dict)),
                ('wrong_input_report', models.JSONField(blank=True, default=dict)),
                ('backend', models.CharField(default='mock', max_length=32)),
                ('created_at', models.DateTimeField(auto_now_add=True, db_index=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('user', models.ForeignKey(blank=True, help_text='Owner of this record. Null for anonymous predictions.', null=True, on_delete=django.db.models.deletion.CASCADE, related_name='prediction_records', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-created_at'],
                'indexes': [models.Index(fields=['user', '-created_at'], name='predictor_p_user_id_90009d_idx'), models.Index(fields=['predicted_class'], name='predictor_p_predict_8a81a9_idx')],
            },
        ),
    ]
