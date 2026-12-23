from django.shortcuts import render, redirect, get_object_or_404
from todolist.models import Task
from todolist.forms import Taskform
from django.contrib import messages
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST


# Homepage
def homepage(request):
    return render(request, "main.html", {})


# Display and Add Tasks

@login_required
def todolist(request):

    if request.method == "POST":

        form_data = Taskform(request.POST)

        if form_data.is_valid():

            task_obj = form_data.save(commit=False)

            task_obj.owner = request.user
            task_obj.is_completed = False

            task_obj.save()

            messages.success(
                request,
                "Task added successfully!"
            )

            return redirect("todolist")

        messages.error(
            request,
            "Please correct the form errors."
        )

    else:
        form_data = Taskform()

    # Get tasks belonging to the logged-in user
    user_tasks = Task.objects.filter(
        owner=request.user
    )

    # Calculate task statistics
    total_tasks = user_tasks.count()

    completed_tasks = user_tasks.filter(
        is_completed=True
    ).count()

    pending_tasks = total_tasks - completed_tasks

    completion_percentage = (
        round(completed_tasks / total_tasks * 100)
        if total_tasks > 0
        else 0
    )

    # Pending tasks first, newest tasks first
    all_task = user_tasks.order_by(
        "is_completed",
        "-id"
    )

    # Pagination
    paginator = Paginator(all_task, 4)

    page_number = request.GET.get("page")

    all_task = paginator.get_page(page_number)

    context = {
        "page": "todolist",
        "all_task": all_task,
        "form_data": form_data,
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "completion_percentage": completion_percentage,
    }

    return render(request, "todolist.html", context)

# Delete Task
@login_required
@require_POST
def delete_task(request, task_id):

    task_obj = get_object_or_404(
        Task,
        id=task_id,
        owner=request.user
    )

    task_name = task_obj.task

    task_obj.delete()

    messages.success(
        request,
        f"Task - {task_name} deleted successfully!"
    )

    return redirect("todolist")


# Edit Task
@login_required
def edit_task(request, task_id):

    task_obj = get_object_or_404(
        Task,
        id=task_id,
        owner=request.user
    )

    if request.method == "POST":

        form_data = Taskform(
            request.POST,
            instance=task_obj
        )

        if form_data.is_valid():

            form_data.save()

            messages.success(
                request,
                "Task updated successfully!"
            )

            return redirect("todolist")

        messages.error(request, "Please correct the form errors.")

    else:
        form_data = Taskform(instance=task_obj)

    context = {
        "task_obj": task_obj,
        "form_data": form_data
    }

    return render(request, "edit.html", context)


# Mark Task as Completed
@login_required
@require_POST
def complete_task(request, task_id):

    task_obj = get_object_or_404(
        Task,
        id=task_id,
        owner=request.user
    )

    task_obj.is_completed = True

    task_obj.save(update_fields=["is_completed"])

    messages.success(
        request,
        "Task marked as completed!"
    )

    return redirect("todolist")


# Mark Task as Pending
@login_required
@require_POST
def pending_task(request, task_id):

    task_obj = get_object_or_404(
        Task,
        id=task_id,
        owner=request.user
    )

    task_obj.is_completed = False

    task_obj.save(update_fields=["is_completed"])

    messages.success(
        request,
        "Task marked as pending!"
    )

    return redirect("todolist")


# Contact Page
def contact(request):
    return render(request, "contact.html", {})


# About Page
def about(request):
    return render(request, "about.html", {})


# Blog Page
def blog(request):
    return render(request, "blog.html", {})