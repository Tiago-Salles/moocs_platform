# MOOCs Platform - Django

A Django-based MOOCs (Massive Open Online Courses) platform with comprehensive course management, user profiles, enrollments, and reviews.

## Features

- **Course Management**: Create and manage courses with categories, tags, and content
- **User Profiles**: User registration with detailed profiles and skill levels
- **Enrollments**: Track user course enrollments and progress
- **Reviews**: Course ratings and reviews system
- **Instructor Management**: Instructor profiles and course assignments

## Models

### Courses App
- `Category`: Course categories
- `Tag`: Course tags for classification
- `Instructor`: Instructor profiles linked to users
- `Course`: Main course model with comprehensive fields
- `CourseContent`: Individual course content items

### Users App
- `UserProfile`: Extended user profile information

### Enrollments App
- `Enrollment`: User course enrollments with progress tracking

### Reviews App
- `Review`: Course reviews and ratings

## Setup

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Database Setup**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

3. **Create Superuser**:
   ```bash
   python manage.py createsuperuser
   ```

4. **Populate Sample Data**:
   ```bash
   python manage.py populate_data --courses 50 --users 100 --enrollments 200 --reviews 150
   ```

5. **Run Development Server**:
   ```bash
   python manage.py runserver
   ```

## Management Commands

- `populate_data`: Populate database with sample data using factories
  - `--categories`: Number of categories to create (default: 10)
  - `--tags`: Number of tags to create (default: 20)
  - `--instructors`: Number of instructors to create (default: 15)
  - `--courses`: Number of courses to create (default: 50)
  - `--users`: Number of users to create (default: 100)
  - `--enrollments`: Number of enrollments to create (default: 200)
  - `--reviews`: Number of reviews to create (default: 150)

## Serializers

All models have corresponding serializers for API integration:
- `CourseSerializer`: Full course details with related data
- `CourseListSerializer`: Simplified course list view
- `UserProfileSerializer`: User profile information
- `EnrollmentSerializer`: Enrollment details
- `ReviewSerializer`: Review and rating information

## Database Configuration

The platform is configured to use PostgreSQL. Update the database settings in `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'moocs_db',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

## Admin Interface

Access the Django admin interface at `/admin/` to manage:
- Categories and Tags
- Instructors and Courses
- User Profiles
- Enrollments and Reviews
- Course Content

## API Endpoints

The platform includes URL patterns for future API development:
- `/api/courses/` - Course management
- `/api/users/` - User management
- `/api/enrollments/` - Enrollment tracking
- `/api/reviews/` - Review system
