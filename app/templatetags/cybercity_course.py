"""Read-only course entry point for existing SOC exercises."""
from django import template
from django.db.models import F
from django.utils import timezone

from ..models import CyberCitySOCScenario, Enrollment

register = template.Library()


def available_scenarios(user, activity, now=None):
    if not user.is_authenticated or not user.is_active:
        return []
    now = now or timezone.now()
    course = activity.course
    if not course.is_active or course.is_archived:
        return []
    for item in (course, activity):
        if ((item.available_from and item.available_from > now)
                or (item.available_until and item.available_until <= now)):
            return []
    if not Enrollment.objects.filter(course=course, user=user).exists():
        return []
    return list(CyberCitySOCScenario.objects.filter(
        course_activity=activity, status="published", team__members=user,
        team__city_id=F("city_id"),
    ).select_related("city", "team").distinct().order_by("title", "pk")[:100])


def assessment_progress(user, activity):
    """Return the student's own progress for currently accessible scenarios."""
    from ..models import CyberCitySOCInvestigation, FileSubmission
    scenarios = available_scenarios(user, activity)
    if not scenarios:
        return [], None
    investigations = {
        row.scenario_id: row for row in CyberCitySOCInvestigation.objects.filter(
            student=user, scenario_id__in=[scenario.pk for scenario in scenarios])
    }
    for scenario in scenarios:
        investigation = investigations.get(scenario.pk)
        scenario.progress_label = (
            "Not started" if investigation is None
            else "In progress" if investigation.status == "draft"
            else "Instructor reviewed" if investigation.status == "submitted"
                and investigation.reviewed_at is not None and investigation.score is not None
            else "Submitted for review" if investigation.status == "submitted"
            else "Status unavailable"
        )
    submission = FileSubmission.objects.filter(activity=activity, user=user).first()
    submission_status = (
        "No file submission recorded" if submission is None
        else "File submission graded" if submission.is_graded
        else "File submitted"
    )
    return scenarios, submission_status


@register.inclusion_tag("labtech/includes/cybercity_course_scenarios.html", takes_context=True)
def cybercity_course_scenarios(context, activity):
    request = context.get("request")
    scenarios, submission_status = assessment_progress(request.user, activity) if request else ([], None)
    return {"scenarios": scenarios, "submission_status": submission_status}


@register.simple_tag(takes_context=True)
def cybercity_reservation_available(context, activity):
    from django.conf import settings
    from ..cybercity_course_reservation import course_access
    from ..models import CyberCityCourseReservation
    request = context.get("request")
    if not request or not request.user.is_authenticated:
        return False
    if not getattr(settings, "CYBERCITY_COURSE_RESERVATIONS_ENABLED", False):
        return False
    if CyberCityCourseReservation.objects.filter(user=request.user, activity=activity).exists():
        return True
    return course_access(request.user, activity) and activity.cybercity_resources.exists()
