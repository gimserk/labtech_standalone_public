from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [('app','0090_cybercity_wazuh_attempt'),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(name='CyberCityCheckmkAttempt',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('hostname',models.CharField(max_length=200)),
            ('address',models.GenericIPAddressField(protocol='IPv4')),
            ('folder',models.CharField(max_length=200)),
            ('target',models.CharField(max_length=64)),
            ('token_digest',models.CharField(max_length=64,unique=True)),
            ('status',models.CharField(max_length=24,default='applying',choices=[
                ('applying','Applying'),('configured','Host configuration observed'),
                ('rejected','Rejected before write'),('uncertain','Manual inspection required')])),
            ('created_at',models.DateTimeField(auto_now_add=True)),
            ('finished_at',models.DateTimeField(null=True,blank=True)),
            ('city',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='checkmk_attempts',to='app.cybercity')),
            ('machine',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to='app.cybercitymachine')),
            ('actor',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to=settings.AUTH_USER_MODEL)),
        ],options={'ordering':['-created_at','-pk']}),
    ]
