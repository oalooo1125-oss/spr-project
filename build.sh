#!/usr/bin/env bash
pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py makemigrations main
python manage.py migrate
python manage.py createsuperuser --noinput --username admin --email admin@example.com || true