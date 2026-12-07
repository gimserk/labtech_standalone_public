from django.conf import settings
from django.db import migrations,models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies=[('app','0096_cybercity_maintenance_claim'),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[migrations.CreateModel(name='CyberCityMaintenanceRecovery',fields=[
        ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
        ('vmid',models.PositiveIntegerField()),
        ('generation',models.PositiveBigIntegerField()),
        ('operation',models.CharField(max_length=32)),
        ('claim_digest',models.CharField(max_length=64,unique=True)),
        ('evidence',models.CharField(max_length=500)),
        ('created_at',models.DateTimeField(auto_now_add=True)),
        ('city',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='maintenance_recoveries',to='app.cybercity')),
        ('machine',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to='app.cybercitymachine')),
        ('actor',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to=settings.AUTH_USER_MODEL)),
    ],options={'ordering':['-created_at','-pk']})]
