from django.db import migrations,models

class Migration(migrations.Migration):
    dependencies=[('app','0098_cybercity_allocation_guard')]
    operations=[
        migrations.AddField(model_name='cybercityenrollmentwork',name='readiness_checked_at',field=models.DateTimeField(null=True,blank=True)),
        migrations.AddField(model_name='cybercityenrollmentwork',name='readiness_state',field=models.CharField(max_length=40,blank=True,default='')),
        migrations.AddField(model_name='cybercityenrollmentwork',name='readiness_reason',field=models.CharField(max_length=200,blank=True,default='')),
    ]
