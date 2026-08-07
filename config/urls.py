from django.contrib import admin
from django.urls import path, include
from accounts import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),

    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("register/", views.register_view, name="register"),

    path("dashboard/", views.dashboard, name="dashboard"),

    path("student-dashboard/", views.student_dashboard, name="student_dashboard"),
    path("teacher-dashboard/", views.teacher_dashboard, name="teacher_dashboard"),
    path("admin-dashboard/", views.admin_dashboard, name="admin_dashboard"),

    path("students/", include("students.urls")),
    path("teachers/", include("teachers.urls")),
    path("courses/", include("courses.urls")),
    path("attendance/", include("attendance.urls")),
    path("results/", include("results.urls")),
]