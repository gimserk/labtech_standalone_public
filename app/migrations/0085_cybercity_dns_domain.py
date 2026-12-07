from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('app', '0084_cybercity_dhcp_deployment')]
    operations = [
        migrations.AddField(model_name='cybercity', name='dns_domain',
            field=models.CharField(max_length=253, blank=True,
                help_text='Dedicated internal DNS suffix, such as city1.test. Blank disables DNS planning.')),
    ]
