import factory
from django.contrib.auth.models import User
from factory.django import DjangoModelFactory
from .models import Category, Tag, Instructor, Course, CourseContent


class CategoryFactory(DjangoModelFactory):
    class Meta:
        model = Category

    name = factory.Sequence(lambda n: f"Category {n}")
    description = factory.Faker('text', max_nb_chars=200)


class TagFactory(DjangoModelFactory):
    class Meta:
        model = Tag

    name = factory.Sequence(lambda n: f"Tag {n}")
    color = factory.Faker('hex_color')


class UserFactory(DjangoModelFactory):
    class Meta:
        model = User

    username = factory.Sequence(lambda n: f"user{n}")
    email = factory.LazyAttribute(lambda obj: f"{obj.username}@example.com")
    first_name = factory.Faker('first_name')
    last_name = factory.Faker('last_name')
    is_active = True


class InstructorFactory(DjangoModelFactory):
    class Meta:
        model = Instructor

    user = factory.SubFactory(UserFactory)
    bio = factory.Faker('text', max_nb_chars=500)
    expertise = factory.Faker('sentence', nb_words=3)


class CourseFactory(DjangoModelFactory):
    class Meta:
        model = Course

    title = factory.Faker('sentence', nb_words=4)
    description = factory.Faker('text', max_nb_chars=1000)
    short_description = factory.Faker('text', max_nb_chars=200)
    category = factory.SubFactory(CategoryFactory)
    instructor = factory.SubFactory(InstructorFactory)
    duration_hours = factory.Faker('random_int', min=1, max=100)
    difficulty_level = factory.Faker('random_element', elements=['beginner', 'intermediate', 'advanced', 'expert'])
    language = factory.Faker('random_element', elements=['en', 'es', 'fr', 'de', 'pt'])
    price = factory.Faker('pydecimal', left_digits=3, right_digits=2, positive=True)
    is_active = True
    is_featured = factory.Faker('boolean', chance_of_getting_true=20)

    @factory.post_generation
    def tags(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            for tag in extracted:
                self.tags.add(tag)
        else:
            for _ in range(5):
                tag = TagFactory()
                self.tags.add(tag)


class CourseContentFactory(DjangoModelFactory):
    class Meta:
        model = CourseContent

    course = factory.SubFactory(CourseFactory)
    title = factory.Faker('sentence', nb_words=3)
    description = factory.Faker('text', max_nb_chars=300)
    content_type = factory.Faker('random_element', elements=['video', 'text', 'quiz', 'assignment', 'resource'])
    duration_minutes = factory.Faker('random_int', min=5, max=120)
    order = factory.Sequence(lambda n: n)
    is_required = factory.Faker('boolean', chance_of_getting_true=80)
    is_free = factory.Faker('boolean', chance_of_getting_true=70)
    video_url = factory.Faker('url')
    text_content = factory.Faker('text', max_nb_chars=2000)
