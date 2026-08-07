from django.urls import path
from . import views

urlpatterns = [
    path("", views.attendance_list, name="attendance_list"),
    path("add/", views.attendance_create, name="attendance_create"),
    path("delete/<int:id>/", views.attendance_delete, name="attendance_delete"),
]