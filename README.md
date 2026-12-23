# TodoManager

TodoManager is a web-based task management application built using Django. It helps users organize their daily tasks, track their progress and manage personal to-do lists.

Users can create an account, log in and manage their own tasks without accessing tasks belonging to other users.

## Features

- User registration, login and logout.
- Add, view, edit and delete personal tasks.
- Mark tasks as completed or pending.
- Newly created tasks are marked as pending by default.
- Pending tasks appear before completed tasks, with newer tasks displayed first within each group.
- View total, pending and completed task counts.
- Track task completion through a progress bar.
- Paginated task list with four tasks per page.
- Dynamic navigation based on login status.
- Protected task pages and user-specific task access.
- Django admin panel.
- Home, About, Contact and Blog pages.

## Tech Stack

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Database:** SQLite
- **Version Control:** Git and GitHub

## Local Setup

### 1. Clone the repository

Make sure Python 3.13 and Git are installed on your system.

```bash
git clone https://github.com/AmolAmbhore-works/todomanager.git
cd todomanager
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables (optional)

The `.env.example` file contains the supported environment variables.

The project reads environment variables from the operating system rather than loading `.env` files automatically. The default settings are sufficient for local development.

To generate a Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Set the generated key in your terminal.

Windows PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = "your-generated-key"
```

macOS/Linux:

```bash
export DJANGO_SECRET_KEY="your-generated-key"
```

Never commit actual secret keys or private environment files to GitHub.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

Internet access is required to load Bootstrap styling from the CDN.

## Application Routes

| Page | URL |
|---|---|
| Home | `/` |
| My Tasks | `/todolist` |
| Registration | `/account/register/` |
| Login | `/account/login/` |
| About | `/about` |
| Contact | `/contact` |
| Blog | `/blog` |
| Django Admin | `/admin/` |

Users must log in before accessing their personal task list.

## Django Admin

To access the Django admin panel, create a superuser:

```bash
python manage.py createsuperuser
```

Start the server and visit http://127.0.0.1:8000/admin/.

## Project Structure

```text
todomanager/
├── TodoManager/
│   ├── settings.py
│   └── urls.py
├── todolist/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
├── users/
│   ├── templates/
│   ├── forms.py
│   ├── views.py
│   └── urls.py
├── templates/
│   └── base.html
├── static/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

- `TodoManager/` contains the main project configuration and URL routing.
- `todolist/` handles task management, database models, forms and tests.
- `users/` handles user registration, login and logout.
- `templates/` contains the shared website layout.
- `static/` contains static assets used by the application.

## Security

The application uses Django's built-in authentication and session management. Passwords are stored as hashes rather than plain text.

Task ownership is checked on the backend to prevent users from accessing or modifying other users' tasks. Task deletion, status changes and logout use POST requests with CSRF protection.


## Current Project Status

The core functionality of TodoManager is completed and tested locally.

The application currently uses SQLite and Django's development server. It has not been deployed online and is not intended for production use in its current configuration.

## Future Enhancements

- Task deadlines and priorities.
- Task descriptions and categories.
- Search and filtering.
- Improved dashboard and user interface.
- AI-powered task breakdown.
- Natural language task creation.
- Live deployment.

## Author

Amol Ambhore

Developed as an MCA academic project.