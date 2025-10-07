import factory
from factory.django import DjangoModelFactory
from django.contrib.auth.models import User
from courses.models import Course
from .models import Enrollment


class EnrollmentFactory(DjangoModelFactory):
    class Meta:
        model = Enrollment

    user = factory.SubFactory('users.factories.UserFactory')
    course = factory.SubFactory('courses.factories.CourseFactory')
    completion_status = factory.Faker('random_element', elements=['enrolled', 'in_progress', 'completed', 'dropped'])
    progress_percentage = factory.Faker('pydecimal', left_digits=2, right_digits=2, min_value=0, max_value=100)
    last_accessed_at = factory.Faker('date_time_this_month')
