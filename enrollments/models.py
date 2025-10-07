from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from courses.models import Course


class Enrollment(models.Model):
    """Enrollment model"""
    COMPLETION_STATUS_CHOICES = [
        ('enrolled', 'Enrolled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('dropped', 'Dropped'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateTimeField(auto_now_add=True)
    completion_status = models.CharField(max_length=20, choices=COMPLETION_STATUS_CHOICES, default='enrolled')
    progress_percentage = models.DecimalField(
        max_digits=5, 
        decimal_places=2, 
        default=0.00,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    last_accessed_at = models.DateTimeField(auto_now=True)
    completed_at = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ['user', 'course']
        ordering = ['-enrollment_date']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.course.title}"

    def save(self, *args, **kwargs):
        # Auto-update completion status based on progress
        if self.progress_percentage >= 100:
            self.completion_status = 'completed'
            if not self.completed_at:
                from django.utils import timezone
                self.completed_at = timezone.now()
        elif self.progress_percentage > 0:
            self.completion_status = 'in_progress'
        super().save(*args, **kwargs)
