from django.contrib import admin
from django.urls import path, include


urlpatterns = [
path('admin/', admin.site.urls),
path('', include('students.urls')), # HTML + JSON
path('api/', include('students.api_urls')), # DRF router -> /api/students/
]