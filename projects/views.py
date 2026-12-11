from http import HTTPStatus

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from team_finder.utils import paginate

from .forms import ProjectForm
from .models import Project
from .services import get_projects, json_error, toggle_relation, with_favorites


def project_list(request):
    with_favorites(request)
    page_obj = paginate(request, get_projects())
    return render(
        request,
        "projects/project_list.html",
        {"projects": page_obj, "page_obj": page_obj, "query_prefix": ""},
    )


@login_required
def favorite_projects(request):
    with_favorites(request)
    projects = get_projects().filter(interested_users=request.user)
    return render(
        request, "projects/favorite_projects.html", {"projects": projects}
    )


def project_detail(request, project_id):
    with_favorites(request)
    project = get_object_or_404(get_projects(), pk=project_id)
    return render(
        request, "projects/project-details.html", {"project": project}
    )


def _project_form(request, project=None):
    form = ProjectForm(request.POST or None, instance=project)
    if form.is_valid():
        is_new = project is None
        project = form.save(commit=False)
        if is_new:
            project.owner = request.user
        project.save()
        if is_new:
            project.participants.add(request.user)
        return redirect(project)
    return render(
        request,
        "projects/create-project.html",
        {"form": form, "is_edit": project is not None},
    )


@login_required
def create_project(request):
    return _project_form(request)


@login_required
def edit_project(request, project_id):
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id != request.user.pk:
        raise PermissionDenied
    return _project_form(request, project)


@require_POST
def toggle_favorite(request, project_id):
    if not request.user.is_authenticated:
        return json_error("Требуется авторизация", HTTPStatus.UNAUTHORIZED)
    project = get_object_or_404(Project, pk=project_id)
    favorited = toggle_relation(request.user.favorites, project)
    return JsonResponse({"status": "ok", "favorited": favorited})


@require_POST
def complete_project(request, project_id):
    if not request.user.is_authenticated:
        return json_error("Требуется авторизация", HTTPStatus.UNAUTHORIZED)
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id != request.user.pk:
        return json_error(
            "Только автор может завершить проект", HTTPStatus.FORBIDDEN
        )
    if project.status != Project.Status.OPEN:
        return json_error("Проект уже завершён", HTTPStatus.BAD_REQUEST)
    project.status = Project.Status.CLOSED
    project.save(update_fields=["status"])
    return JsonResponse({"status": "ok", "project_status": project.status})


@require_POST
def toggle_participate(request, project_id):
    if not request.user.is_authenticated:
        return json_error("Требуется авторизация", HTTPStatus.UNAUTHORIZED)
    project = get_object_or_404(Project, pk=project_id)
    if project.owner_id == request.user.pk:
        return json_error(
            "Автор всегда участвует в своём проекте", HTTPStatus.BAD_REQUEST
        )
    participant = toggle_relation(project.participants, request.user)
    return JsonResponse({"status": "ok", "participant": participant})
