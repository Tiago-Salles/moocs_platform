from django.contrib import admin
from .models import Category, Tag, Instructor, Course, CourseContent


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'color', 'created_at']
    search_fields = ['name']
    list_filter = ['created_at']


@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ['user', 'expertise', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'expertise']
    list_filter = ['created_at']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'instructor', 'category', 'difficulty_level', 'price', 'is_active', 'created_at']
    list_filter = ['category', 'difficulty_level', 'language', 'is_active', 'is_featured', 'created_at']
    search_fields = ['title', 'description', 'instructor__user__first_name', 'instructor__user__last_name']
    filter_horizontal = ['tags']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(CourseContent)
class CourseContentAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'content_type', 'duration_minutes', 'order', 'is_required']
    list_filter = ['content_type', 'is_required', 'is_free', 'created_at']
    search_fields = ['title', 'description', 'course__title']
    ordering = ['course', 'order']
