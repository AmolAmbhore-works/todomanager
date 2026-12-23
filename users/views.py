from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login, logout
from django.views.decorators.http import require_POST
from django.contrib import messages
from .forms import CustomRegistrationForm


# User Registration
def register(request):
    if request.user.is_authenticated:
        return redirect("todolist")
    
    if request.method == "POST":
        register_form = CustomRegistrationForm(request.POST)

        if register_form.is_valid():
            register_form.save()

            messages.success(
                request,
                "Account created successfully! Please log in."
            )

            return redirect("login")

    else:
        register_form = CustomRegistrationForm()

    return render(request, "register.html", {
        "register_form": register_form
    })


# User Login
def login_user(request):
    if request.user.is_authenticated:
        return redirect("todolist")

    if request.method == "POST":
        login_form = AuthenticationForm(
            request=request,
            data=request.POST
        )

        if login_form.is_valid():
            user = login_form.get_user()

            login(request, user)

            messages.success(request, "Login successful!")

            return redirect("todolist")

    else:
        login_form = AuthenticationForm(request=request)

    return render(request, "login.html", {
        "login_form": login_form
    })


# User Logout
@require_POST
def logout_user(request):
    logout(request)

    messages.success(request, "Logged out successfully!")

    return redirect("login")