
from django.urls import path
from .views import (
    login_view,
    logout_view,
    register_view,
    dashboard,
    student_dashboard,
    teacher_dashboard,
    admin_dashboard,
    home,
)

urlpatterns = [
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("register/", register_view, name="register"),

    path("dashboard/", dashboard, name="dashboard"),
    path("", home, name="home"),
    path(
        "student-dashboard/",
        student_dashboard,
        name="student_dashboard"
    ),

    path(
        "teacher-dashboard/",
        teacher_dashboard,
        name="teacher_dashboard"
    ),

    path(
        "admin-dashboard/",
        admin_dashboard,
        name="admin_dashboard"
    ),
]