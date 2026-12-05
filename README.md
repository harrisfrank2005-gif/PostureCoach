# PostureCoach: Exercise Posture Corrector

A web-dev lab project covering 10 experiments. Learn correct exercise form (images, animations, videos),
log posture check-ins, and track your progress on a chart dashboard.

## Folder map (one folder/feature per experiment)

| Exp | Topic | Where it lives |
|----|-------|----------------|
| 1 | Basic webpage (HTML & CSS) | `exp1_html_css/index.html` (just double-click it) |
| 2 | Form validation with JavaScript | `exp2_js_validation/index.html` + `validate.js` (also `static/js/main.js` in Django) |
| 3 | Simple Django project | `django_project/` (`manage.py`, `posturecoach/settings.py`, `coach` app) |
| 4 | Django templates + dynamic content | `django_project/coach/templates/coach/` (base.html, loops, inheritance, include) |
| 5 | CRUD with Django ORM | `coach/models.py`, `coach/views.py` (Exercise + CheckIn CRUD) |
| 6 | Signup / Login / Logout | `views.signup`, `coach/urls.py`, `login.html`, `signup.html` |
| 7 | Profile image upload + validation | `Profile` model, `coach/validators.py`, `profile.html` |
| 8 | Pagination | `views._paginate`, `_pagination.html` (exercises, check-ins) |
| 9 | Deployment | `DEPLOY.md`, `build.sh`, `requirements.txt` |
| 10 | Final CRUD full-stack app + Git | The whole `django_project/` + `GIT_GUIDE.md` |

## Run the Django app (Windows / Mac / Linux)

```bash
cd django_project
python -m venv venv
venv\Scripts\activate            # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations coach
python manage.py migrate
python manage.py seed_exercises   # adds 5 sample exercises with images + animated GIFs
python manage.py createsuperuser  # for /admin/
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Features
- Exercise library with search, category filter and pagination
- Correct vs incorrect form images, animated posture-correction GIFs, YouTube embeds or uploaded video files
- Signup, login, logout; profile with photo upload (JPG/PNG, max 2 MB)
- Posture check-ins: add, view, edit, delete (only your own), filter by exercise
- Dashboard with Chart.js trend and per-exercise charts
- Daily posture tip and a 5-minute stretch-break timer (JavaScript)
- Client-side (JS) and server-side (Django) validation
- Django admin for managing everything

## Adding videos
Open any exercise, click **Edit**, then either paste a YouTube link into "YouTube link" or upload an
MP4/WEBM file in "Video file" (max 50 MB). The detail page shows whichever you provide.

## Tech
Python, Django, SQLite, HTML, CSS, JavaScript, Chart.js, Pillow, WhiteNoise.
