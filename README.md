# TodoManager

A Django web application for creating and organizing everyday tasks.

## Features
- Add, view, edit and delete tasks.
- Mark tasks completed or pending.
- Paginated task list (four tasks per page).
- User registration and Django admin.
- Home, About, Contact and Blog pages.

## Tech stack
Python, Django, SQLite, HTML, CSS and Bootstrap (CDN).

## Local setup

1. Install Python 3.13 and Git. Clone this repository using the URL shown under GitHub’s Code button, then open a terminal in the folder containing `manage.py`.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate it on Windows PowerShell:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   On macOS/Linux use `source .venv/bin/activate`.
4. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```
5. Optional local configuration: `.env.example` lists supported environment variables. Settings read operating-system environment variables, not `.env` files automatically. Defaults work locally; a temporary secret key is generated if none is supplied. For a stable local key, generate one with `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` and set `DJANGO_SECRET_KEY` in your shell (PowerShell: `$env:DJANGO_SECRET_KEY = "your-generated-key"`; macOS/Linux: `export DJANGO_SECRET_KEY="your-generated-key"`). Never commit real keys.
6. Create the local database and start the server:
   ```bash
   python manage.py migrate
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/ in your browser. Task list: `/todolist`; registration: `/account/register/`. Internet access is needed for CDN styling.
8. Optional admin setup: run `python manage.py createsuperuser` and visit `/admin/`.

## Project structure
- `TodoManager/`: Django configuration and root URL routing.
- `todolist/`: task model, forms, views, templates and migrations.
- `users/`: registration form, view and template.
- `templates/`: shared layout.
- `static/`: static assets.

## Current limitations
Registration exists, but login/logout and per-user task isolation are not implemented. Tasks are shared; delete and status-change routes use GET. This is a local development project, not production-ready. No live deployment is supplied.
