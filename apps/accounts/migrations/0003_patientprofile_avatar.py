from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('accounts', '0002_passwordresetotp'),
    ]

    operations = [
        migrations.AddField(
            model_name='patientprofile',
            name='avatar',
            field=models.ImageField(blank=True, help_text='Optional profile photo (JPG, PNG or WebP).', null=True, upload_to='avatars/'),
        ),
    ]
