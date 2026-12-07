from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('app', '0082_cybercity_address_inventory')]
    operations = [
        migrations.AddField(model_name='cybercity', name='firewall_wan_mode', field=models.CharField(max_length=12, blank=True, default='template', choices=[('template', 'Keep template WAN'), ('sdn', 'SDN VNet'), ('vlan', 'Tagged bridge'), ('bridge', 'Untagged bridge')])),
        migrations.AddField(model_name='cybercity', name='firewall_wan_network', field=models.CharField(max_length=64, blank=True)),
        migrations.AddField(model_name='cybercity', name='firewall_wan_vlan', field=models.PositiveIntegerField(null=True, blank=True)),
        migrations.AddField(model_name='cybercity', name='firewall_wan_nic', field=models.CharField(max_length=5, blank=True, default='net0')),
        migrations.AddField(model_name='cybercitymachine', name='network_override_mode', field=models.CharField(max_length=12, blank=True, default='inherit', choices=[('inherit', 'Inherit city network'), ('sdn', 'SDN VNet'), ('vlan', 'Tagged bridge'), ('bridge', 'Untagged bridge')])),
        migrations.AddField(model_name='cybercitymachine', name='network_override_name', field=models.CharField(max_length=64, blank=True)),
        migrations.AddField(model_name='cybercitymachine', name='network_override_vlan', field=models.PositiveIntegerField(null=True, blank=True)),
        migrations.AddField(model_name='cybercitymachine', name='network_override_nic', field=models.CharField(max_length=5, blank=True, default='net0')),
    ]
