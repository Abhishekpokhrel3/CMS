from django.urls import path
from . import views

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("course/create/", views.course_create, name="course_create"),
    path("course/edit/<int:id>/", views.course_edit, name="course_edit"),
    path("course/delete/<int:id>/", views.course_delete, name="course_delete"),

    path("subjects/", views.subject_list, name="subject_list"),
    path("subjects/create/", views.subject_create, name="subject_create"),
    path("subjects/edit/<int:id>/", views.subject_edit, name="subject_edit"),
    path("subjects/delete/<int:id>/", views.subject_delete, name="subject_delete"),
]