
from django.shortcuts import render, redirect, get_object_or_404
from todolist.models import Task
from todolist.forms import Taskform
from django.contrib import messages
from django.core.paginator import Paginator


# Homepage
def homepage(request):
    return render(request, "main.html", {})


# Display and Add Tasks
def todolist(request):

    if request.method == "POST":
        form_data = Taskform(request.POST)

        if form_data.is_valid():
            form_data.save()
            messages.success(request, "Task added successfully")
            return redirect("todolist")

        messages.error(request, "Something is wrong.")

    all_task = Task.objects.all().order_by('id')

    paginator = Paginator(all_task, 4)

    page_number = request.GET.get('page')

    all_task = paginator.get_page(page_number)

    print("Current page:", all_task.number)
    print("Total pages:", paginator.num_pages)
    print("Total tasks:", paginator.count)

    context = {
        'page': 'todolist',
        'all_task': all_task,
    }

    return render(request, "todolist.html", context)


# Delete Task
def delete_task(request, task_id):

    task_obj = get_object_or_404(Task, id=task_id)

    task_name = task_obj.task
    task_obj.delete()

    messages.success(request, f"Task-{task_name} Deleted.")

    return redirect("todolist")


# Edit Task
def edit_task(request, task_id):

    task_obj = get_object_or_404(Task, id=task_id)

    if request.method == "POST":

        form_data = Taskform(request.POST, instance=task_obj)

        if form_data.is_valid():
            form_data.save()

            messages.success(
                request,
                "Task Updated successfully!!"
            )

            return redirect("todolist")

        messages.error(request, "Something is wrong in Updation")

    else:
        form_data = Taskform(instance=task_obj)

    context = {
        'task_obj': task_obj,
        'form_data': form_data
    }

    return render(request, "edit.html", context)


def complete_task(request,task_id):
    task_obj=Task.objects.get(id=task_id)
    task_obj.is_completed=True
    task_obj.save()
    messages.success(request,"Status changed successfully!!")
    return redirect("todolist")

def pending_task(request,task_id):
    task_obj=Task.objects.get(id=task_id)
    task_obj.is_completed=False
    task_obj.save()
    messages.success(request,"Status changed successfully to uncompleted!!")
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
