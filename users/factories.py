import factory
from django.contrib.auth.models import User
from factory.django import DjangoModelFactory
from faker import Faker
from .models import UserProfile
from uuid import uuid4


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User

    username = factory.LazyFunction(lambda: str(uuid4()))
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    is_active = True


class UserProfileFactory(DjangoModelFactory):
    class Meta:
        model = UserProfile

    user = factory.SubFactory(UserFactory)
    bio = factory.Faker('text', max_nb_chars=500)
    age = factory.Faker('random_int', min=18, max=80)
    location = factory.Faker('city')
    skill_level = factory.Faker('random_element', elements=['beginner', 'intermediate', 'advanced', 'expert'])

    @factory.lazy_attribute
    def interests(self):
        return [Faker().word() for _ in range(5)]