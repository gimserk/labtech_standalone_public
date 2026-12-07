from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [("app", "0099_cybercity_enrollment_readiness")]
    operations = [
        migrations.CreateModel(
            name="CyberCityCourseMachine",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("activity", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                    related_name="cybercity_resources", to="app.filesubmissionactivity")),
                ("machine", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                    related_name="course_resources", to="app.cybercitymachine")),
            ],
            options={"constraints": [models.UniqueConstraint(
                fields=("activity", "machine"), name="cc_course_machine_unique")]},
        ),
    ]
