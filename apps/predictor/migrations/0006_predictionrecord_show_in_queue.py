from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('predictor', '0005_remove_predictionrecord_model_type'),
    ]

    operations = [
        migrations.AddField(
            model_name='predictionrecord',
            name='show_in_queue',
            field=models.BooleanField(db_index=True, default=True),
        ),
    ]
