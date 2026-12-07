from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app','0087_cybercity_dns_publication'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='CyberCityAcceptanceRun', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('created_at', models.DateTimeField(auto_now_add=True)),
            ('configuration_digest', models.CharField(max_length=64)),
            ('checklist_version', models.PositiveIntegerField(default=1)),
            ('results', models.JSONField(default=dict)),
            ('status', models.CharField(max_length=16, choices=[
                ('passed','Operator reported pass'), ('failed','Operator reported failure'), ('incomplete','Incomplete')])),
            ('actor', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ('city', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='acceptance_runs', to='app.cybercity')),
        ], options={'ordering':['-created_at','-pk']}),
    ]
