from django.urls import path
from . import views


app_name = "students"


urlpatterns = [
path("", views.student_list, name="list"),
path("add/", views.student_create, name="add"),
path("students.json", views.student_list_json, name="list_json"),
]