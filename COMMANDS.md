# Common Django Commands

This document provides a quick reference for common Django management commands used in this project.

## Database Commands

### Apply Migrations
```bash
python manage.py migrate
```
Creates database tables based on model definitions.

### Create Migrations
```bash
python manage.py makemigrations
```
Detects changes in models and creates migration files.

### Show Migration Status
```bash
python manage.py showmigrations
```
Shows which migrations have been applied.

### Reset Database (Use with Caution!)
```bash
# Delete the database file
rm db.sqlite3

# Recreate migrations
python manage.py migrate
```

---

## User Management

### Create Superuser (Admin)
```bash
python manage.py createsuperuser
```
Creates an admin user to access `/admin/` panel.

### Change User Password
```bash
python manage.py changepassword [username]
```
Interactively change a user's password.

### Create Test Data
```bash
python load_test_data.py
```
Loads test users and tasks (custom script in project root).

---

## Development Server

### Start Development Server
```bash
python manage.py runserver
```

### Run on Specific Port
```bash
python manage.py runserver 8001
```

### Run on All IPs (for network access)
```bash
python manage.py runserver 0.0.0.0:8000
```

---

## Shell and Testing

### Django Shell (Interactive Python)
```bash
python manage.py shell
```

#### Common Shell Commands
```python
# Import models
from tasks.models import Task, UserProfile
from django.contrib.auth.models import User

# Query examples
User.objects.all()
Task.objects.filter(task_status='pending')
Task.objects.filter(user__username='john_doe')

# Create example
from django.contrib.auth.models import User
user = User.objects.get(username='john_doe')

from datetime import datetime
from tasks.models import Task
Task.objects.create(
    user=user,
    task_date=datetime.now().date(),
    task_description='Test task from shell',
    task_status='pending'
)
```

### Run Tests
```bash
python manage.py test
```

---

## Django Admin

### Collect Static Files (Production)
```bash
python manage.py collectstatic
```

### Check Project Status
```bash
python manage.py check
```

### Show Installed Apps
```bash
python manage.py showmigrations --list
```

---

## Database Inspection

### Access SQLite Database Directly

#### Windows (using PowerShell)
```powershell
# Install sqlite3 if not present
choco install sqlite

# Open database
sqlite3 db.sqlite3
```

#### Common SQLite Commands
```sql
-- Show all tables
.tables

-- Show table schema
.schema tasks_task

-- Query tasks
SELECT * FROM tasks_task;

-- Query users
SELECT * FROM auth_user;

-- Count records
SELECT COUNT(*) FROM tasks_task;
```

---

## Common Issues & Solutions

### "ModuleNotFoundError: No module named 'django'"
```bash
pip install django==5.0.0
```

### "Port 8000 already in use"
```bash
# Use different port
python manage.py runserver 8001

# Or find and kill process (Windows)
netstat -ano | findstr :8000
taskkill /PID [PID_NUMBER] /F
```

### Database Locked Error
```bash
# Delete database and restart
rm db.sqlite3
python manage.py migrate
python manage.py runserver
```

### Migration Conflicts
```bash
# Check migration status
python manage.py showmigrations tasks

# Create empty migration if needed
python manage.py makemigrations --empty tasks --name fix_something
```

---

## Production Commands

### Compile Messages
```bash
python manage.py compilemessages
```

### Generate SECRET_KEY
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

### Create Backups
```bash
# Backup database
cp db.sqlite3 db.sqlite3.backup

# Dump data
python manage.py dumpdata > backup.json

# Load data
python manage.py loaddata backup.json
```

---

## Project-Specific Commands

### Create Test Data
```bash
python load_test_data.py
```

Creates sample users and tasks for testing:
- john_doe / +1234567890 / TestPassword123!
- jane_smith / +9876543210 / SecurePass456!
- bob_wilson / +5555555555 / MyPassword789!

---

## Environment Variables

### Set DEBUG Mode (Development)
Already set to True in settings.py

### Change Database (optional)
Edit `todolist/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'todolist_db',
        'USER': 'postgres',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

Then install: `pip install psycopg2-binary`

---

## Useful Resources

- [Django Official Documentation](https://docs.djangoproject.com/)
- [Django Management Commands](https://docs.djangoproject.com/en/5.0/ref/django-admin/)
- [Django ORM Queries](https://docs.djangoproject.com/en/5.0/topics/db/queries/)
- [Django Models](https://docs.djangoproject.com/en/5.0/topics/db/models/)

---

**Last Updated**: February 10, 2026
**Django Version**: 5.0
**Python Version**: 3.8+
