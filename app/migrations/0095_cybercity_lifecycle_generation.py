from django.db import migrations,models

class Migration(migrations.Migration):
    dependencies=[('app','0094_cybercity_enrollment_job')]
    operations=[
        migrations.AddField(model_name='cybercitymachine',name='lifecycle_generation',
            field=models.PositiveBigIntegerField(default=0,editable=False)),
        migrations.AddField(model_name='cybercityenrollmentwork',name='generation',
            field=models.PositiveBigIntegerField(default=0)),
        migrations.AddField(model_name='cybercityenrollmentjob',name='generation',
            field=models.PositiveBigIntegerField(default=0)),
        migrations.RemoveConstraint(model_name='cybercityenrollmentwork',name='cc_enroll_work_unique'),
        migrations.AddConstraint(model_name='cybercityenrollmentwork',constraint=models.UniqueConstraint(
            fields=('machine','vmid','generation','connector'),name='cc_enroll_work_unique')),
    ]
