from rest_framework import serializers
from .models import Enrollment


class EnrollmentSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)
    instructor_name = serializers.CharField(source='course.instructor.get_full_name', read_only=True)

    class Meta:
        model = Enrollment
        fields = [
            'id', 'user', 'user_name', 'course', 'course_title', 'instructor_name',
            'enrollment_date', 'completion_status', 'progress_percentage',
            'last_accessed_at', 'completed_at', 'created_at', 'updated_at'
        ]
        read_only_fields = ['enrollment_date', 'created_at', 'updated_at']


class EnrollmentCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ['user', 'course']

    def create(self, validated_data):
        # Check if enrollment already exists
        if Enrollment.objects.filter(
            user=validated_data['user'],
            course=validated_data['course']
        ).exists():
            raise serializers.ValidationError("User is already enrolled in this course.")
        
        return super().create(validated_data)


class EnrollmentUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Enrollment
        fields = ['completion_status', 'progress_percentage']

    def validate_progress_percentage(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("Progress percentage must be between 0 and 100.")
        return value
