from django.db import migrations

class Migration(migrations.Migration):

    dependencies = [
        ('predictor', '0004_phone_image_model_type'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='predictionrecord',
            name='model_type',
        ),
    ]
