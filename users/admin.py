from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'age', 'location', 'skill_level', 'created_at']
    list_filter = ['skill_level', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'user__email', 'location']
    readonly_fields = ['created_at', 'updated_at']
