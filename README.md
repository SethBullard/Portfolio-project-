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
- Contact submissions are stored in the configured database and available under **Contact messages** in the Django admin.

## Deploy on Render

Create a Python Web Service pointing to the repository root.

**Build Command**

```sh
pip install -r requirements.txt && python manage.py collectstatic --noinput
```

**Start Command**

```sh
python manage.py migrate --noinput && gunicorn config.wsgi:application --bind "0.0.0.0:$PORT"
```

| Environment variable | Value |
| --- | --- |
| `PYTHON_VERSION` | `3.14.10` |
| `DJANGO_DEBUG` | `0` |
| `DJANGO_SECRET_KEY` | A long random secret. Keep it in Render. |
| `DATABASE_URL` | The Internal Database URL from a Render Postgres instance in the same region. |

Render supplies the port and the service hostname. For a custom domain, add its hostname to `DJANGO_ALLOWED_HOSTS` and its full HTTPS origin to `DJANGO_CSRF_TRUSTED_ORIGINS`. Both accept comma-separated values.

Without `DATABASE_URL`, the app uses SQLite and changes, including contact messages and admin accounts, can be lost on Render restarts or deploys. WhiteNoise serves the committed static assets. Admin-uploaded project images require separate media hosting in production.

To generate a secret locally, run `python -c 'import secrets; print(secrets.token_urlsafe(64))'`.
