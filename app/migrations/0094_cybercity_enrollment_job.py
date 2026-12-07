from django.conf import settings
from django.db import migrations,models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies=[('app','0093_cybercity_enrollment_work'),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[migrations.CreateModel(name='CyberCityEnrollmentJob',fields=[
        ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
        ('vmid',models.PositiveIntegerField()),
        ('connector',models.CharField(max_length=12,choices=[('wazuh','Wazuh'),('checkmk','Checkmk')])),
        ('token_digest',models.CharField(max_length=64,unique=True)),
        ('status',models.CharField(max_length=24,default='queued',choices=[
            ('queued','Queued'),('running','Running'),('requested','Enrollment requested'),
            ('configured','Host configuration observed'),('rejected','Rejected before execution'),
            ('uncertain','Manual inspection required'),('dispatch_failed','Dispatch unconfirmed')])),
        ('created_at',models.DateTimeField(auto_now_add=True)),
        ('started_at',models.DateTimeField(null=True,blank=True)),
        ('finished_at',models.DateTimeField(null=True,blank=True)),
        ('city',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='enrollment_jobs',to='app.cybercity')),
        ('machine',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to='app.cybercitymachine')),
        ('actor',models.ForeignKey(null=True,on_delete=django.db.models.deletion.SET_NULL,to=settings.AUTH_USER_MODEL)),
    ],options={'ordering':['-created_at','-pk']})]
