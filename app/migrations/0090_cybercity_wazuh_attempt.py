from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app','0089_cybercity_enrollment_policy'),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='CyberCityWazuhAttempt',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('machine_identity',models.CharField(max_length=120)),
            ('vmid',models.PositiveIntegerField()),
            ('manager_address',models.GenericIPAddressField(protocol='IPv4')),
            ('token_digest',models.CharField(max_length=64,unique=True)),
            ('status',models.CharField(max_length=24,default='applying',choices=[
                ('applying','Applying'),('requested','Enrollment requested'),
                ('rejected','Rejected before invocation'),('uncertain','Manual inspection required')])),
            ('created_at',models.DateTimeField(auto_now_add=True)),
            ('finished_at',models.DateTimeField(null=True,blank=True)),
            ('city',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='wazuh_attempts',to='app.cybercity')),
            ('machine',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to='app.cybercitymachine')),
            ('actor',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to=settings.AUTH_USER_MODEL)),
        ],options={'ordering':['-created_at','-pk']}),
    ]
