from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.urls import reverse
from .models import Student
from .forms import StudentForm


# HTML: list students


def student_list(request):
   students = Student.objects.order_by("name")
   return render(request, "students/student_list.html", {"students": students})


# HTML: add a new student via form (GET/POST)


def student_create(request):
   if request.method == "POST":
    form = StudentForm(request.POST)
    if form.is_valid():
        form.save()
        return redirect(reverse("students:list"))
   else:
        form = StudentForm()
   return render(request, "students/student_form.html", {"form": form})


# Simple JSON (non-DRF) endpoint also returning all students


def student_list_json(request):
     data = list(Student.objects.values("id", "name", "age", "grade", "email"))
     return JsonResponse({"results": data})