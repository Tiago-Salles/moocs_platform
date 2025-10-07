from django.contrib import admin
from .models import Review


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'course', 'rating', 'helpful_votes', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'course__title', 'review_text']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['-created_at']
