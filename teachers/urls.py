from django.urls import path

from .views import (
    teacher_list,
    teacher_create,
    teacher_edit,
    teacher_delete,
    teacher_detail,
)

urlpatterns = [
    path("", teacher_list, name="teacher_list"),
    path("add/", teacher_create, name="teacher_create"),
    path("view/<int:id>/", teacher_detail, name="teacher_detail"),
    path("edit/<int:id>/", teacher_edit, name="teacher_edit"),
    path("delete/<int:id>/", teacher_delete, name="teacher_delete"),
]