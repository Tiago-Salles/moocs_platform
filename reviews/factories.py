import factory
from factory.django import DjangoModelFactory
from django.contrib.auth.models import User
from courses.models import Course
from .models import Review


class ReviewFactory(DjangoModelFactory):
    class Meta:
        model = Review

    user = factory.SubFactory('users.factories.UserFactory')
    course = factory.SubFactory('courses.factories.CourseFactory')
    rating = factory.Faker('random_int', min=1, max=5)
    review_text = factory.Faker('text', max_nb_chars=1000)
    helpful_votes = factory.Faker('random_int', min=0, max=50)
