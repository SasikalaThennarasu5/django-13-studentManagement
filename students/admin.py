from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "grade", "age")
    search_fields = ("name", "email", "grade")
    list_filter = ("grade",)