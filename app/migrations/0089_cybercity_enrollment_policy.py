from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app','0088_cybercity_acceptance_run'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='CyberCityEnrollmentPolicy', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('wazuh_enabled', models.BooleanField(default=False)),
            ('checkmk_enabled', models.BooleanField(default=False)),
            ('enroll_on_provision', models.BooleanField(default=False)),
            ('reconcile_on_reset', models.BooleanField(default=False)),
            ('updated_at', models.DateTimeField(auto_now=True)),
            ('city', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='enrollment_policy', to='app.cybercity')),
            ('updated_by', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
        ]),
    ]
