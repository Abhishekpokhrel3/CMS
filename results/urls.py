from django.urls import path
from . import views

urlpatterns = [
    path("", views.result_list, name="result_list"),
    path("add/", views.result_create, name="result_create"),
    path("delete/<int:id>/", views.result_delete, name="result_delete"),
]