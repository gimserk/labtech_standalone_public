from django.db import migrations,models
import django.db.models.deletion

class Migration(migrations.Migration):
    dependencies=[('app','0092_cybercity_checkmk_discovery')]
    operations=[
        migrations.CreateModel(name='CyberCityEnrollmentWork',fields=[
            ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
            ('vmid',models.PositiveIntegerField()),
            ('connector',models.CharField(max_length=12,choices=[('wazuh','Wazuh'),('checkmk','Checkmk')])),
            ('created_at',models.DateTimeField(auto_now_add=True)),
            ('city',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='enrollment_work',to='app.cybercity')),
            ('machine',models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,related_name='enrollment_work',to='app.cybercitymachine')),
        ],options={'ordering':['-created_at','-pk']}),
        migrations.AddConstraint(model_name='cybercityenrollmentwork',constraint=models.UniqueConstraint(
            fields=('machine','vmid','connector'),name='cc_enroll_work_unique')),
    ]
