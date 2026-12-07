from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app','0085_cybercity_dns_domain'), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='CyberCityDNSAssignment', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('asset_key', models.CharField(max_length=64)),
            ('hostname', models.CharField(max_length=253)),
            ('address', models.GenericIPAddressField(protocol='IPv4')),
            ('evidence', models.CharField(max_length=160)),
            ('method', models.CharField(max_length=16, choices=[('static','Static address'), ('reservation','DHCP reservation')])),
            ('confirmed_at', models.DateTimeField(auto_now=True)),
            ('actor', models.ForeignKey(null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ('city', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='dns_assignments', to='app.cybercity')),
        ], options={'ordering':['hostname'], 'constraints':[
            models.UniqueConstraint(fields=['city','asset_key'], name='cc_dns_asset_unique'),
            models.UniqueConstraint(fields=['city','hostname'], name='cc_dns_name_unique'),
            models.UniqueConstraint(fields=['city','address'], name='cc_dns_address_unique'),
        ]}),
    ]
