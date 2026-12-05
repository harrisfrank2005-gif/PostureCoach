# Experiment 9: Deploying PostureCoach

Before deploying, make sure it runs locally and `git push` is done (see GIT_GUIDE.md).

## Option A: PythonAnywhere (easiest, free, no credit card)

1. Create a free account at pythonanywhere.com.
2. Open a **Bash console** and clone your repo:
   ```bash
   git clone https://github.com/<your-username>/PostureCoach.git
   cd PostureCoach/django_project
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python manage.py makemigrations coach   # skip if migrations are already committed
   python manage.py migrate
   python manage.py seed_exercises
   python manage.py createsuperuser
   python manage.py collectstatic --no-input
   ```
3. **Web tab** > Add a new web app > Manual configuration > pick your Python version.
4. Set **Source code** and **Working directory** to `/home/<user>/PostureCoach/django_project`.
5. Set **Virtualenv** to `/home/<user>/PostureCoach/django_project/venv`.
6. Edit the **WSGI file**: delete everything and use
   ```python
   import os, sys
   path = '/home/<user>/PostureCoach/django_project'
   if path not in sys.path:
       sys.path.insert(0, path)
   os.environ['DJANGO_SETTINGS_MODULE'] = 'posturecoach.settings'
   os.environ['DEBUG'] = 'False'
   os.environ['SECRET_KEY'] = 'put-a-long-random-string-here'
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
7. In **Static files** add two mappings:
   - URL `/media/` -> `/home/<user>/PostureCoach/django_project/media`
   - URL `/static/` -> `/home/<user>/PostureCoach/django_project/staticfiles`
8. Click **Reload**. Your site is at `https://<user>.pythonanywhere.com`.

## Option B: Render

1. Push the repo to GitHub.
2. New > **Web Service** > connect the repo.
3. Build command: `./build.sh`
4. Start command: `cd django_project && gunicorn posturecoach.wsgi`
5. Environment variables: `SECRET_KEY` (any long random string), `DEBUG` = `False`, `PYTHON_VERSION` = `3.12.3`
6. Note: Render's free tier has an ephemeral disk, so uploaded images/profile photos and the SQLite DB reset
   on redeploy. That is fine for a lab demo. For permanent storage, use PythonAnywhere or a managed database.

## Deployment checklist
- [ ] `DEBUG=False` and a real `SECRET_KEY` set through environment variables
- [ ] `ALLOWED_HOSTS` includes your domain (already allows *.pythonanywhere.com and *.onrender.com)
- [ ] `collectstatic` run
- [ ] `/media/` mapped (PythonAnywhere) so uploaded images show
- [ ] Superuser created, sample data seeded
- [ ] Take a screenshot of the live URL for your lab report
