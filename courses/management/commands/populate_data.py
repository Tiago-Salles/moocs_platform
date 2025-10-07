from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from courses.factories import CategoryFactory, TagFactory, CourseFactory, CourseContentFactory, InstructorFactory
from users.factories import UserFactory, UserProfileFactory
from enrollments.factories import EnrollmentFactory
from reviews.factories import ReviewFactory


class Command(BaseCommand):
    help = 'Populate the database with sample data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--categories',
            type=int,
            default=10,
            help='Number of categories to create'
        )
        parser.add_argument(
            '--tags',
            type=int,
            default=20,
            help='Number of tags to create'
        )
        parser.add_argument(
            '--instructors',
            type=int,
            default=15,
            help='Number of instructors to create'
        )
        parser.add_argument(
            '--courses',
            type=int,
            default=50,
            help='Number of courses to create'
        )
        parser.add_argument(
            '--users',
            type=int,
            default=100,
            help='Number of users to create'
        )
        parser.add_argument(
            '--enrollments',
            type=int,
            default=200,
            help='Number of enrollments to create'
        )
        parser.add_argument(
            '--reviews',
            type=int,
            default=150,
            help='Number of reviews to create'
        )

    def handle(self, *args, **options):
        self.stdout.write('Starting data population...')

        # Create categories
        self.stdout.write('Creating categories...')
        categories = CategoryFactory.create_batch(options['categories'])
        self.stdout.write(f'Created {len(categories)} categories')

        # Create tags
        self.stdout.write('Creating tags...')
        tags = TagFactory.create_batch(options['tags'])
        self.stdout.write(f'Created {len(tags)} tags')

        # Create instructors
        self.stdout.write('Creating instructors...')
        instructors = InstructorFactory.create_batch(options['instructors'])
        self.stdout.write(f'Created {len(instructors)} instructors')

        # Create courses
        self.stdout.write('Creating courses...')
        courses = []
        for i in range(options['courses']):
            course = CourseFactory()
            # Add random tags to course
            import random
            num_tags = random.randint(1, 5)
            course.tags.set(random.sample(tags, num_tags))
            courses.append(course)
        self.stdout.write(f'Created {len(courses)} courses')

        # Create course content
        self.stdout.write('Creating course content...')
        content_count = 0
        for course in courses:
            num_content = random.randint(3, 10)
            for i in range(num_content):
                CourseContentFactory(course=course, order=i+1)
                content_count += 1
        self.stdout.write(f'Created {content_count} course content items')

        # Create users
        self.stdout.write('Creating users...')
        users = UserFactory.create_batch(options['users'])
        self.stdout.write(f'Created {len(users)} users')

        # Create user profiles
        self.stdout.write('Creating user profiles...')
        for user in users:
            UserProfileFactory(user=user)
        self.stdout.write(f'Created {len(users)} user profiles')

        # Create enrollments
        self.stdout.write('Creating enrollments...')
        enrollments = []
        for i in range(options['enrollments']):
            user = random.choice(users)
            course = random.choice(courses)
            # Check if enrollment already exists
            if not EnrollmentFactory._meta.model.objects.filter(user=user, course=course).exists():
                enrollment = EnrollmentFactory(user=user, course=course)
                enrollments.append(enrollment)
        self.stdout.write(f'Created {len(enrollments)} enrollments')

        # Create reviews
        self.stdout.write('Creating reviews...')
        reviews = []
        for i in range(options['reviews']):
            user = random.choice(users)
            course = random.choice(courses)
            # Check if review already exists
            if not ReviewFactory._meta.model.objects.filter(user=user, course=course).exists():
                review = ReviewFactory(user=user, course=course)
                reviews.append(review)
        self.stdout.write(f'Created {len(reviews)} reviews')

        self.stdout.write(
            self.style.SUCCESS('Data population completed successfully!')
        )
