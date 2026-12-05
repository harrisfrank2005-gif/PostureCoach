#!/usr/bin/env bash
# Build script for Render (Exp 9). Build command: ./build.sh
set -o errexit
cd django_project
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
python manage.py seed_exercises
