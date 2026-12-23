from django.urls import path
from users import views as users_views

urlpatterns = [
    path("register/", users_views.register, name="register"),
    path("login/", users_views.login_user, name="login"),
    path("logout/", users_views.logout_user, name="logout"),
]