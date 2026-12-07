from django.db import migrations,models

class Migration(migrations.Migration):
    dependencies=[('app','0095_cybercity_lifecycle_generation')]
    operations=[
        migrations.AddField(model_name='cybercitymachine',name='maintenance_claim',field=models.CharField(max_length=64,blank=True,default='',editable=False)),
        migrations.AddField(model_name='cybercitymachine',name='maintenance_operation',field=models.CharField(max_length=32,blank=True,default='',editable=False)),
        migrations.AddField(model_name='cybercitymachine',name='maintenance_started_at',field=models.DateTimeField(null=True,blank=True,editable=False)),
    ]
