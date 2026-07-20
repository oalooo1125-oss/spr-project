import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'spr_project.settings')

# Автоматически применяем миграции при запуске
from django.core.management import call_command
call_command('makemigrations', 'main', interactive=False)
call_command('migrate', interactive=False)

application = get_wsgi_application()