from django.contrib.auth import get_user_model
from django.http import JsonResponse

from .models import Project

User = get_user_model()


def get_projects():
    return Project.objects.select_related("owner").prefetch_related(
        "participants"
    )


def with_favorites(request):
    if request.user.is_authenticated:
        request.user = User.objects.prefetch_related("favorites").get(
            pk=request.user.pk
        )


def toggle_relation(related_manager, obj):
    if is_related := related_manager.filter(pk=obj.pk).exists():
        related_manager.remove(obj)
    else:
        related_manager.add(obj)
    return not is_related


def json_error(message, status):
    return JsonResponse({"status": "error", "message": message}, status=status)
