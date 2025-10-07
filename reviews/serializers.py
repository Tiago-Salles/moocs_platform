from rest_framework import serializers
from .models import Review


class ReviewSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.get_full_name', read_only=True)
    course_title = serializers.CharField(source='course.title', read_only=True)
    instructor_name = serializers.CharField(source='course.instructor.get_full_name', read_only=True)

    class Meta:
        model = Review
        fields = [
            'id', 'user', 'user_name', 'course', 'course_title', 'instructor_name',
            'rating', 'review_text', 'helpful_votes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['helpful_votes', 'created_at', 'updated_at']


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['user', 'course', 'rating', 'review_text']

    def create(self, validated_data):
        # Check if review already exists
        if Review.objects.filter(
            user=validated_data['user'],
            course=validated_data['course']
        ).exists():
            raise serializers.ValidationError("User has already reviewed this course.")
        
        return super().create(validated_data)

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value


class ReviewUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['rating', 'review_text']

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5.")
        return value
