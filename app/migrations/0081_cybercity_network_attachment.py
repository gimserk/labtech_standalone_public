from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app', '0080_align_soc_activity_primary_keys')]
    operations = [
        migrations.AddField(model_name='cybercity', name='network_mode',
            field=models.CharField(max_length=12, default='template', blank=True,
                choices=[('template', 'Keep template networking'), ('sdn', 'Proxmox SDN VNet'),
                         ('vlan', 'Bridge with VLAN'), ('bridge', 'Untagged bridge')])),
        migrations.AddField(model_name='cybercity', name='network_server',
            field=models.ForeignKey('app.proxmoxserver', null=True, blank=True,
                on_delete=django.db.models.deletion.PROTECT, related_name='+')),
        migrations.AddField(model_name='cybercity', name='network_name',
            field=models.CharField(max_length=64, blank=True,
                help_text='Discover existing VNets and bridges from the selected Proxmox server.')),
        migrations.AddField(model_name='cybercity', name='firewall_lan_nic',
            field=models.CharField(max_length=5, default='net1', blank=True,
                help_text='Existing pfSense LAN NIC; the WAN NIC is left unchanged.')),
    ]
