# Deployment Guide

Guide for deploying the Task Management application to production.

---

## Table of Contents
1. [Pre-Deployment Checklist](#pre-deployment-checklist)
2. [Environment Setup](#environment-setup)
3. [Security Configuration](#security-configuration)
4. [Database Setup](#database-setup)
5. [Deployment Platforms](#deployment-platforms)
6. [Monitoring & Maintenance](#monitoring--maintenance)

---

## Pre-Deployment Checklist

- [ ] All tests passing
- [ ] DEBUG = False in settings.py
- [ ] SECRET_KEY generated and stored securely
- [ ] ALLOWED_HOSTS configured
- [ ] Database backups created
- [ ] Static files collected
- [ ] SSL certificate obtained
- [ ] Environment variables configured
- [ ] Logging configured
- [ ] Error monitoring setup (Sentry, etc.)

---

## Environment Setup

### 1. Production Settings

Edit `todolist/settings.py`:

```python
# Security
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# Generate new SECRET_KEY
SECRET_KEY = 'your-secret-key-here'

# Database (PostgreSQL recommended)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'todolist'),
        'USER': os.getenv('DB_USER', 'postgres'),
        'PASSWORD': os.getenv('DB_PASSWORD', ''),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}

# Static files
STATIC_ROOT = '/var/www/todolist/static/'
STATIC_URL = '/static/'

# Media files
MEDIA_ROOT = '/var/www/todolist/media/'
MEDIA_URL = '/media/'

# Security headers
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {...}

# CORS (if needed)
CORS_ALLOWED_ORIGINS = [
    'https://yourdomain.com',
]
```

### 2. Export SECRET_KEY

Generate a new secure key:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Store this securely in your environment variables.

### 3. Create `.env` File

```bash
# Database
DB_NAME=todolist_production
DB_USER=postgres_user
DB_PASSWORD=secure_password_here
DB_HOST=db.example.com
DB_PORT=5432

# Django
SECRET_KEY=your-generated-random-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Email (optional, for notifications)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

---

## Security Configuration

### 1. HTTPS/SSL

```python
# Force HTTPS
SECURE_SSL_REDIRECT = True

# HTTP Strict Transport Security
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```

### 2. Password Security

```python
# Additional password validators
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 12,  # Increased from default 8
        }
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]
```

### 3. Firewall Rules

Open ports:
- Port 80 (HTTP - redirect to HTTPS)
- Port 443 (HTTPS)
- Port 22 (SSH - admin only)

Close port 8000 (development server port).

### 4. Database Security

```sql
-- Create limited user for Django
CREATE USER django_user WITH PASSWORD 'strong_password';
GRANT ALL PRIVILEGES ON DATABASE todolist TO django_user;
ALTER ROLE django_user SET client_encoding TO 'utf8';
ALTER ROLE django_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE django_user SET default_transaction_deferrable TO on;
ALTER ROLE django_user SET timezone TO 'UTC';
```

---

## Database Setup

### 1. PostgreSQL Installation

```bash
# Ubuntu/Debian
sudo apt-get install postgresql postgresql-contrib

# Windows
# Download from https://www.postgresql.org/download/

# macOS
brew install postgresql
```

### 2. Create Database

```sql
CREATE DATABASE todolist;
CREATE USER todolist_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE todolist TO todolist_user;
```

### 3. Apply Migrations

```bash
python manage.py migrate
```

### 4. Create Superuser

```bash
python manage.py createsuperuser
```

---

## Deployment Platforms

### Option 1: Heroku

```bash
# Install Heroku CLI
# Create Procfile
echo "web: gunicorn todolist.wsgi" > Procfile

# Create runtime.txt
echo "python-3.11.4" > runtime.txt

# Install dependencies
pip install gunicorn whitenoise dj-database-url

# Deploy
heroku login
heroku create your-app-name
heroku config:set SECRET_KEY=your-secret-key
heroku config:set DEBUG=False
git push heroku main
heroku run python manage.py migrate
```

### Option 2: AWS EC2

```bash
# Launch Ubuntu 22.04 instance
# Connect via SSH

# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install Python and dependencies
sudo apt-get install python3-pip python3-venv
sudo apt-get install postgresql postgresql-contrib
sudo apt-get install nginx supervisor

# Clone repository
git clone https://github.com/yourrepo/todolist.git
cd todolist/todolist

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Python packages
pip install -r requirements.txt
pip install gunicorn psycopg2-binary

# Configure Nginx
# Create /etc/nginx/sites-available/todolist
# Configure supervisor for gunicorn
```

### Option 3: DigitalOcean App Platform

```bash
# Create app.yaml
name: todolist
services:
- name: web
  github:
    repo: yourrepo/todolist
    branch: main
  build_command: pip install -r requirements.txt && python manage.py collectstatic --noinput
  run_command: gunicorn todolist.wsgi:application
  envs:
  - key: DEBUG
    value: "False"
  - key: SECRET_KEY
    scope: RUN_AND_BUILD_TIME
    value: ${APP_DOMAIN}

databases:
- name: todolist-db
  engine: PG
  version: "12"
  production: true

# Deploy
doctl apps create --spec app.yaml
```

### Option 4: PythonAnywhere

1. Create account at [pythonanywhere.com](https://www.pythonanywhere.com)
2. Upload project files
3. Create virtual environment
4. Configure web app
5. Set up WSGI file
6. Configure static files

---

## Using Gunicorn Server

### 1. Install Gunicorn

```bash
pip install gunicorn
```

### 2. Test Gunicorn

```bash
gunicorn --bind 0.0.0.0:8000 todolist.wsgi:application
```

### 3. Create Systemd Service

Create `/etc/systemd/system/todolist.service`:

```ini
[Unit]
Description=Task Management Application
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/todolist/todolist
ExecStart=/var/www/todolist/venv/bin/gunicorn --workers 4 --bind 0.0.0.0:8000 todolist.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
```

Start service:

```bash
sudo systemctl start todolist
sudo systemctl enable todolist
```

---

## Nginx Configuration

Create `/etc/nginx/sites-available/todolist.conf`:

```nginx
upstream todolist_app {
    server 127.0.0.1:8000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    charset utf-8;
    client_max_body_size 10M;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        alias /var/www/todolist/static/;
    }

    location / {
        proxy_pass http://todolist_app;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # SSL configuration (use Let's Encrypt)
    listen 443 ssl http2;
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;
}

# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}
```

Enable site:

```bash
sudo ln -s /etc/nginx/sites-available/todolist.conf /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

---

## SSL Certificate (Let's Encrypt)

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

---

## Monitoring & Maintenance

### 1. Error Logging

```python
# settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': '/var/log/todolist/error.log',
        },
    },
    'root': {
        'handlers': ['file'],
        'level': 'ERROR',
    },
}
```

### 2. Automated Backups

```bash
#!/bin/bash
# backup.sh
TIMESTAMP=$(date +"%Y%m%d_%H%M%S")
pg_dump todolist > /backups/todolist_$TIMESTAMP.sql
gzip /backups/todolist_$TIMESTAMP.sql

# Schedule with cron
# 0 2 * * * /var/www/todolist/backup.sh
```

### 3. Monitor Server Health

```bash
# Check system resources
free -h  # Memory
df -h    # Disk
top      # CPU usage

# Check application logs
tail -f /var/log/todolist/error.log
sudo journalctl -u todolist -f
```

### 4. Regular Database Maintenance

```sql
-- Vacuum and analyze
VACUUM ANALYZE;

-- Check slow queries
SELECT query, calls, mean_time FROM pg_stat_statements ORDER BY mean_time DESC LIMIT 10;
```

---

## Updating in Production

```bash
# Pull latest code
git pull origin main

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Restart application
sudo systemctl restart todolist
```

---

## Troubleshooting

### Application Won't Start

```bash
# Check logs
sudo journalctl -u todolist -xe
tail -f /var/log/todolist/error.log

# Test Gunicorn
gunicorn --reload todolist.wsgi:application

# Check syntax
python manage.py check
```

### High Memory Usage

```bash
# Increase Gunicorn workers
# Reduce in gunicorn service configuration
ExecStart=/path/to/gunicorn --workers 2 --max-requests 1000 ...

# Restart
sudo systemctl restart todolist
```

### Database Connection Issues

```bash
# Test database connection
python manage.py dbshell

# Check database logs
sudo tail -f /var/log/postgresql/postgresql.log
```

---

## Performance Optimization

### 1. Caching

```python
# Redis cache
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
    }
}
```

### 2. Database Optimization

```sql
-- Create indexes
CREATE INDEX idx_task_user_date ON tasks_task(user_id, task_date);
CREATE INDEX idx_task_status ON tasks_task(task_status);
```

### 3. Content Compression

```nginx
# In Nginx config
gzip on;
gzip_types text/plain text/css text/xml text/javascript application/x-javascript application/xml+rss;
gzip_min_length 1000;
```

---

## Security Best Practices

1. Regular security updates
2. Keep dependencies updated
3. Use strong passwords
4. Enable two-factor authentication (if applicable)
5. Regular security audits
6. Backup sensitive data
7. Monitor access logs
8. Keep Django updated
9. Use HTTPS with valid certificate
10. Regular penetration testing

---

**Deployment Status**: Ready for production ✅
**Last Updated**: February 10, 2026
**Maintainer**: Your Name
