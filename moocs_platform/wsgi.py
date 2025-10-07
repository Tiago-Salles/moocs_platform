"""
WSGI config for moocs_platform project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moocs_platform.settings')

application = get_wsgi_application()
