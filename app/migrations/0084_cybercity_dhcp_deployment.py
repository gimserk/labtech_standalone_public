from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app', '0083_cybercity_network_overrides'),
                    migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='CyberCityDHCPDeployment', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('created_at', models.DateTimeField(auto_now_add=True)),
            ('finished_at', models.DateTimeField(null=True, blank=True)),
            ('fingerprint', models.CharField(max_length=64)),
            ('token_digest', models.CharField(max_length=64, unique=True)),
            ('backup_reference', models.CharField(max_length=160)),
            ('before', models.JSONField(default=dict)),
            ('after', models.JSONField(default=dict)),
            ('target', models.CharField(max_length=64)),
            ('interface', models.CharField(max_length=32)),
            ('status', models.CharField(max_length=24, default='applying', choices=[
                ('applying','Applying'), ('verified','Configuration verified'),
                ('review_required','Manual review required'), ('rejected','Rejected before write')])),
            ('note', models.CharField(max_length=240, blank=True)),
            ('actor', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ('city', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='dhcp_deployments', to='app.cybercity')),
        ], options={'ordering': ['-created_at', '-pk']}),
    ]
