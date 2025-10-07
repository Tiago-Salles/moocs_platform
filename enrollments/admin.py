from django.contrib import admin
from .models import Enrollment


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['user', 'course', 'enrollment_date', 'completion_status', 'progress_percentage', 'last_accessed_at']
    list_filter = ['completion_status', 'enrollment_date', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'course__title']
    readonly_fields = ['enrollment_date', 'created_at', 'updated_at']
    ordering = ['-enrollment_date']
