from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('app', '0081_cybercity_network_attachment')]
    operations = [
        migrations.AddField(model_name='cybercity', name='network_subnet',
            field=models.CharField(max_length=43, blank=True, help_text='IPv4 city network in CIDR notation.')),
        migrations.AddField(model_name='cybercity', name='network_gateway',
            field=models.GenericIPAddressField(protocol='IPv4', null=True, blank=True)),
        migrations.AddField(model_name='cybercity', name='dhcp_provider',
            field=models.CharField(max_length=12, default='unmanaged', blank=True,
                choices=[('unmanaged', 'Not managed / unknown'), ('pfsense', 'City pfSense'),
                         ('external', 'External DHCP'), ('sdn', 'Proxmox SDN'), ('static', 'Static only')])),
        migrations.AddField(model_name='cybercity', name='dhcp_start',
            field=models.GenericIPAddressField(protocol='IPv4', null=True, blank=True)),
        migrations.AddField(model_name='cybercity', name='dhcp_end',
            field=models.GenericIPAddressField(protocol='IPv4', null=True, blank=True)),
        migrations.AddField(model_name='cybercitymachine', name='network_addresses',
            field=models.JSONField(default=list, blank=True, editable=False)),
        migrations.AddField(model_name='cybercitymachine', name='network_observed_at',
            field=models.DateTimeField(null=True, blank=True, editable=False)),
        migrations.AddField(model_name='cybercitymachine', name='network_attempted_at',
            field=models.DateTimeField(null=True, blank=True, editable=False)),
        migrations.AddField(model_name='cybercitymachine', name='network_observed_vmid',
            field=models.PositiveIntegerField(null=True, blank=True, editable=False)),
        migrations.AddField(model_name='cybercitymachine', name='network_error',
            field=models.CharField(max_length=80, blank=True, default='', editable=False)),
    ]
