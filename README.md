# Task Management Web Application

A Django-based task management system with user authentication and a calendar-based task interface.

## Features

### 1. **User Authentication**
- **Sign Up**: Create new accounts with username, phone number, and secure password
- **Login**: Authenticate using phone number and password
- **Password Security**: 
  - Minimum 8 characters
  - Requires uppercase letter
  - Requires numbers
  - Requires special characters
- **Session Management**: Secure session handling after login

### 2. **Database Structure**
- **Users Table**: 
  - Extends Django's built-in User model
  - Stores username and encrypted passwords
  
- **User Profiles Table**:
  - Links to User model (OneToOne relationship)
  - Stores unique phone numbers
  
- **Tasks Table**:
  - task_id (primary key)
  - user_id (foreign key to User)
  - task_date (scheduled date)
  - task_description (task details)
  - task_status (pending/completed)
  - created_at, updated_at timestamps

### 3. **Calendar Interface**
- Monthly calendar view
- **Date Restrictions**:
  - Today and future dates are clickable and enabled
  - Past dates are disabled and cannot be accessed
  - Visual indication of past dates
  
- **Visual Indicators**:
  - Today's date: Highlighted in gradient colors
  - Dates with pending tasks: Orange indicator dot
  - Dates with completed tasks: Green indicator dot
  - Past dates: Grayed out and disabled

### 4. **Task Management**
- **Add Tasks**: Create new tasks for selected dates
- **View Tasks**: See all tasks for a specific date
- **Mark Complete**: Toggle task completion status
- **Delete Tasks**: Remove tasks from the system
- **Task Status Display**: Visual indicators (pending/completed)

### 5. **Security & User Experience**
- User authentication required for all pages except login and signup
- Users see only their own tasks
- CSRF protection on all forms
- Responsive design for mobile and desktop
- Clean error messages and validation

## Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Navigate to project directory**:
   ```bash
   cd D:\todolist\todolist
   ```

2. **Install dependencies** (if needed):
   ```bash
   pip install django
   ```

3. **Run migrations** (if not already done):
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a superuser** (optional, for admin panel):
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

6. **Access the application**:
   - Open browser and go to `http://localhost:8000`
   - Sign up for a new account
   - Log in with your phone number and password
   - Start managing your tasks!

## Application Flow

1. **Anonymous User** → Sign Up / Login pages
2. **After Signup** → Automatically redirected to Login page
3. **After Login** → Home page with calendar
4. **In Home Page**:
   - View monthly calendar
   - Click on today's date or future dates
   - Add, view, complete, or delete tasks
   - Navigate between months

## URL Routes

- `/` - Home page (requires login)
- `/tasks/signup/` - User registration
- `/tasks/login/` - User login
- `/tasks/logout/` - User logout
- `/tasks/add-task/` - Add new task (POST)
- `/tasks/mark-completed/<task_id>/` - Mark task as completed (POST)
- `/tasks/delete-task/<task_id>/` - Delete task (POST)
- `/tasks/api/tasks/` - Get tasks for a date (AJAX)
- `/admin/` - Django admin panel

## Password Requirements

When creating a new account, your password must:
- Be at least 8 characters long
- Contain at least one uppercase letter (A-Z)
- Contain at least one digit (0-9)
- Contain at least one special character (!@#$%^&*(),.?":{}|<>)

## Database

The application uses SQLite (default Django database) stored as `db.sqlite3` in the project root.

### Models

**Task Model**:
```python
- user (ForeignKey to User)
- task_date (DateField)
- task_description (TextField, max 500 chars)
- task_status (CharField: 'pending' or 'completed')
- created_at (DateTimeField, auto)
- updated_at (DateTimeField, auto)
```

**UserProfile Model**:
```python
- user (OneToOneField to User)
- phone_number (CharField, unique)
- created_at (DateTimeField, auto)
- updated_at (DateTimeField, auto)
```

## File Structure

```
todolist/
├── manage.py
├── db.sqlite3
├── todolist/
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration
│   └── ...
├── tasks/
│   ├── migrations/          # Database migrations
│   ├── templates/tasks/
│   │   ├── base.html        # Base template
│   │   ├── signup.html      # Sign up page
│   │   ├── login.html       # Login page
│   │   └── home.html        # Calendar and tasks page
│   ├── static/
│   │   ├── css/             # Custom styles
│   │   └── js/              # Custom scripts
│   ├── models.py            # Database models
│   ├── views.py             # View logic
│   ├── forms.py             # Form definitions
│   ├── urls.py              # App URL routes
│   ├── admin.py             # Admin configuration
│   └── ...
```

## Features Detail

### Sign Up Page
- Username field
- Phone number field (with format validation)
- Password field (with strength requirements)
- Confirm password field
- Form validation with clear error messages
- Automatic redirect to login on success

### Login Page
- Phone number field
- Password field
- Error messages for invalid credentials
- Link to sign up page

### Home Page (Calendar)
- Full month calendar view
- Navigation between months (Previous/Today/Next)
- Task management for selected date
- Visual indicators for task status
- Responsive design

### Task Management
- Add new tasks with description
- View all tasks for selected date
- Mark tasks as completed
- Delete tasks
- Visual distinction between pending and completed tasks

## Validation Rules

**Phone Number**:
- Must be a valid phone number format
- Must be unique across all users
- Supports international formats

**Username**:
- Max 150 characters
- Must be unique
- Allowed characters: Letters, digits, @, ., +, -, _

**Password**:
- Min 8 characters
- At least one uppercase letter
- At least one digit
- At least one special character

**Task Description**:
- Max 500 characters
- Cannot be empty

## Admin Panel

Access the Django admin panel at `/admin/` (requires superuser credentials):
- View and manage all users
- View and manage all tasks
- View user phone numbers
- Filter and search tasks

## CSS Framework

The application uses Bootstrap 5.3 for responsive design and Font Awesome for icons.

## Future Enhancements

Potential improvements for the application:
- Email notifications for tasks
- Task categories and tags
- Recurring tasks
- Task priorities
- Export tasks to CSV/PDF
- Dark mode
- Mobile app
- API endpoints for integration

## Troubleshooting

**Server won't start**:
- Check if port 8000 is already in use
- Run: `python manage.py check`
- Verify migrations are applied

**Database errors**:
- Delete `db.sqlite3` and run migrations again
- Run: `python manage.py migrate --run-syncdb`

**Static files not loading**:
- Run: `python manage.py collectstatic`

**Template not found errors**:
- Verify template directory structure
- Check INSTALLED_APPS in settings.py

## Support

For more information, visit:
- Django Documentation: https://docs.djangoproject.com/
- Bootstrap Documentation: https://getbootstrap.com/docs/
- Django Models: https://docs.djangoproject.com/en/stable/topics/db/models/

---

**Happy task managing!** 📅✅
