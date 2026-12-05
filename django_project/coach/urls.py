from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Exercises
    path("exercises/", views.exercise_list, name="exercise_list"),
    path("exercises/add/", views.exercise_create, name="exercise_create"),
    path("exercises/<int:pk>/", views.exercise_detail, name="exercise_detail"),
    path("exercises/<int:pk>/edit/", views.exercise_update, name="exercise_update"),
    path("exercises/<int:pk>/delete/", views.exercise_delete, name="exercise_delete"),

    # Check-ins
    path("checkins/", views.checkin_list, name="checkin_list"),
    path("checkins/add/", views.checkin_create, name="checkin_create"),
    path("checkins/<int:pk>/edit/", views.checkin_update, name="checkin_update"),
    path("checkins/<int:pk>/delete/", views.checkin_delete, name="checkin_delete"),
    path("dashboard/", views.dashboard, name="dashboard"),

    # Auth + profile
    path("signup/", views.signup, name="signup"),
    path("login/", auth_views.LoginView.as_view(template_name="coach/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/", views.profile, name="profile"),
]
