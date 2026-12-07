from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    dependencies = [("app", "0100_cybercity_course_machine"), migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [
        migrations.CreateModel(
            name="CyberCityCourseReservation",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("vmid", models.PositiveIntegerField()),
                ("generation", models.PositiveBigIntegerField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("expires_at", models.DateTimeField()),
                ("machine", models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name="course_reservation", to="app.cybercitymachine")),
                ("activity", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to="app.filesubmissionactivity")),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
            ],
        ),
    ]
