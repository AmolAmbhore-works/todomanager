from django.urls import path
from todolist import views


urlpatterns = [

    path("", views.homepage, name="homepage"),

    path("todolist", views.todolist, name="todolist"),

    path(
        "delete_task/<int:task_id>",
        views.delete_task,
        name="delete_task"
    ),

    path(
        "edit_task/<int:task_id>",
        views.edit_task,
        name="edit_task"
    ),

    path(
        "todolist/complete_task/<int:task_id>",
        views.complete_task,
        name="complete_task"
    ),

    path(
        "todolist/pending_task/<int:task_id>",
        views.pending_task,
        name="pending_task"
    ),

    path("contact", views.contact, name="contact"),

    path("about", views.about, name="about"),

    path("blog", views.blog, name="blog"),

]