# Smart Internship Management System — Lab 05

Starter implementation for DTI412 Lab 05 (Django Authentication, Access Control & Security).

## 1. Setup (Windows)

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and replace the example `SECRET_KEY` with a private random value.

## 2. Database

The custom user model is already configured in `config/settings.py`. Run:

```bash
python manage.py makemigrations accounts
python manage.py migrate
python manage.py createsuperuser
```

## 3. Run

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/

## 4. Create roles

```bash
python manage.py shell
```

Then:

```python
from django.contrib.auth.models import Group
for name in ["Student", "Lecturer", "Admin"]:
    Group.objects.get_or_create(name=name)
```

Assign users to groups in Django Admin (`/admin/`) or via shell. New registrations are automatically added to Student.

## 5. Main URLs

- `/register/` — create a student account
- `/login/` — login
- `/` — role-based dashboard
- `/profile/` — own profile
- `/create-request/` — student creates an internship request
- `/lecturer/` — lecturer review queue and status updates
- `/admin/` — Django administration

## Security / Git

- `.env` is ignored by Git. Do not commit it.
- `venv/` and `db.sqlite3` are ignored by Git.
- `.env.example` is safe to include; it contains only a placeholder.
- This is a development/classroom starter. Review and harden settings before deployment.
