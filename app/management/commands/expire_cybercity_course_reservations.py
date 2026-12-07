from django.core.management.base import BaseCommand
from django.utils import timezone
from app.models import CyberCityCourseReservation
from app.cybercity_course_reservation import release_reservation


class Command(BaseCommand):
    help = "Release expired local Cyber City reservations; does not revoke remote sessions."

    def handle(self, *args, **options):
        ids = list(CyberCityCourseReservation.objects.filter(
            expires_at__lte=timezone.now()).order_by("expires_at", "pk")
            .values_list("pk", flat=True)[:500])
        released = 0
        for pk in ids:
            try:
                released += int(release_reservation(pk, None, expired_only=True))
            except ValueError:
                self.stderr.write(f"Reservation {pk}: manual reconciliation required.")
        self.stdout.write(f"Released {released} of {len(ids)} expired reservations.")
