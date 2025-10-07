from rest_framework import serializers
from .models import Category, Tag, Instructor, Course, CourseContent


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'created_at', 'updated_at']


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name', 'color', 'created_at']


class InstructorSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(source='get_full_name', read_only=True)
    username = serializers.CharField(source='user.username', read_only=True)
    email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Instructor
        fields = ['id', 'user', 'username', 'email', 'full_name', 'bio', 'expertise', 'profile_picture', 'created_at', 'updated_at']


class CourseContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = CourseContent
        fields = ['id', 'title', 'description', 'content_type', 'duration_minutes', 'order', 'is_required', 'is_free', 'video_url', 'text_content', 'quiz_data', 'created_at', 'updated_at']


class CourseSerializer(serializers.ModelSerializer):
    instructor_name = serializers.CharField(source='instructor.get_full_name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    content = CourseContentSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    total_enrollments = serializers.SerializerMethodField()
    completion_rate = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'short_description', 'category', 'category_name',
            'instructor', 'instructor_name', 'duration_hours', 'difficulty_level', 'language',
            'price', 'is_active', 'is_featured', 'thumbnail', 'video_intro', 'tags', 'content',
            'average_rating', 'total_enrollments', 'completion_rate', 'created_at', 'updated_at', 'published_at'
        ]

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_total_enrollments(self, obj):
        return obj.get_total_enrollments()

    def get_completion_rate(self, obj):
        return obj.get_completion_rate()


class CourseListSerializer(serializers.ModelSerializer):
    """Simplified serializer for course lists"""
    instructor_name = serializers.CharField(source='instructor.get_full_name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    average_rating = serializers.SerializerMethodField()
    total_enrollments = serializers.SerializerMethodField()

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'short_description', 'category_name', 'instructor_name',
            'duration_hours', 'difficulty_level', 'price', 'is_featured',
            'average_rating', 'total_enrollments', 'created_at'
        ]

    def get_average_rating(self, obj):
        return obj.get_average_rating()

    def get_total_enrollments(self, obj):
        return obj.get_total_enrollments()
