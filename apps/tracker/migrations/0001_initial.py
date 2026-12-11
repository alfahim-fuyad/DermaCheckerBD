import apps.tracker.models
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
            name='LesionRecord',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('lesion_id', models.CharField(db_index=True, max_length=32, unique=True)),
                ('label', models.CharField(default='Untitled lesion', help_text='User-friendly label.', max_length=128)),
                ('body_location', models.CharField(blank=True, default='', help_text="Body location (e.g., 'left forearm').", max_length=64)),
                ('notes', models.TextField(blank=True, default='')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='lesion_records', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='FollowUpPhoto',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('image', models.ImageField(max_length=255, upload_to=apps.tracker.models.tracked_image_path)),
                ('captured_at', models.DateField(db_index=True)),
                ('note', models.CharField(blank=True, default='', max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('lesion', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='photos', to='tracker.lesionrecord')),
            ],
            options={
                'ordering': ['captured_at', 'created_at'],
            },
        ),
        migrations.AddIndex(
            model_name='lesionrecord',
            index=models.Index(fields=['user', '-created_at'], name='tracker_les_user_id_0dbdb2_idx'),
        ),
        migrations.AddIndex(
            model_name='followupphoto',
            index=models.Index(fields=['lesion', 'captured_at'], name='tracker_fol_lesion__8908bd_idx'),
        ),
    ]
