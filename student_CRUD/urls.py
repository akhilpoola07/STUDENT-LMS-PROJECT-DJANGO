from django.contrib import admin
from django.urls import path 
from student_CRUD import views



urlpatterns = [
    path("", views.homepage, name="homepage"), 
    path("add_students/", views.add_student, name="add-student"), 
    path("details/<int:id>/",views.details,name = "details"),
    path("delete/<int:id>/", views.delete_student, name="delete-student"), #
]