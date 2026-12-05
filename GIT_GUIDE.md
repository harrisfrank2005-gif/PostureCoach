# Git version control (Experiment 10)

Initialise once in the project root (the `PostureCoach` folder, next to `README.md`):

```bash
git init
git branch -M main
git add .
git commit -m "Initial commit: project structure"
```

## Suggested commit history (one commit per experiment)

```bash
git add exp1_html_css        && git commit -m "Exp 1: static landing page with HTML and CSS"
git add exp2_js_validation   && git commit -m "Exp 2: JavaScript form validation"
git add django_project       && git commit -m "Exp 3: Django project and coach app setup"
# ...then commit as you finish each feature:
git commit -am "Exp 4: templates with inheritance and dynamic exercise list"
git commit -am "Exp 5: Exercise and CheckIn models with CRUD views"
git commit -am "Exp 6: signup, login and logout"
git commit -am "Exp 7: profile photo upload with validation"
git commit -am "Exp 8: pagination for exercises and check-ins"
git commit -am "Exp 9: deployment files and settings"
git commit -am "Exp 10: final polish, dashboard and README"
```

## Branching demo (shows you understand Git)

```bash
git checkout -b feature/dashboard
# make changes
git commit -am "Add Chart.js dashboard"
git checkout main
git merge feature/dashboard
```

## Push to GitHub

1. Create an empty repo on github.com (no README).
2. ```bash
   git remote add origin https://github.com/<your-username>/PostureCoach.git
   git push -u origin main
   ```
3. `git log --oneline` shows your history. Screenshot it for the report.

Never commit `db.sqlite3`, `venv/` or `media/` (already in `.gitignore`).
