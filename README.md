# Technical portfolio

A Django portfolio for six course projects. The first database migration creates the models, and the next one adds the six project entries, including the pickleball demo link.

## Run locally

Use Python 3.12–3.15.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/.

## Edit the portfolio

- Run `python manage.py createsuperuser` and sign in at http://127.0.0.1:8000/admin/. Under **Projects**, edit the six entries and add screenshots, descriptive alternative text, and available demo or GitHub links.
- Update the Resume template and the downloadable Word file at `portfolio/static/portfolio/seth-bullard-resume.docx` when the résumé changes.
- Edit the About and Skills templates under `portfolio/templates/portfolio/` as you finalize your bio and skills.
- Contact submissions are stored in SQLite and available under **Contact messages** in the Django admin.

This setup targets local development. To run with Django debug mode disabled, set `DJANGO_DEBUG=0`, `DJANGO_SECRET_KEY`, and `DJANGO_ALLOWED_HOSTS`. Configure static and uploaded media hosting on the deployment platform.
