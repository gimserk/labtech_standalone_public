from django.db import migrations,models

class Migration(migrations.Migration):
    dependencies=[('app','0097_cybercity_maintenance_recovery')]
    operations=[migrations.AddConstraint(model_name='cybercitymachine',
        constraint=models.CheckConstraint(condition=models.Q(active_user__isnull=True) | models.Q(maintenance_claim=''),
            name='cc_no_student_maintenance'))]
