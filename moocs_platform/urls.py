"""
URL configuration for moocs_platform project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/courses/', include('courses.urls')),
    path('api/users/', include('users.urls')),
    path('api/enrollments/', include('enrollments.urls')),
    path('api/reviews/', include('reviews.urls')),
]
