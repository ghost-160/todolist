# Quick Start Guide - Task Management Application

## ⚡ Quick Setup (30 seconds)

### 1. Install Dependencies
```bash
cd D:\todolist\todolist
pip install -r ../requirements.txt
```

### 2. Run Migrations (Already Done ✓)
```bash
python manage.py migrate
```

### 3. Start Server
```bash
python manage.py runserver
```

### 4. Open Browser
```
http://localhost:8000
```

---

## 🎯 Test the Application

### Create Test Account
1. Click "Sign Up here" link
2. **Username**: testuser
3. **Phone**: +1234567890
4. **Password**: TestPassword123!
5. **Confirm**: TestPassword123!
6. Click "Create Account"

### Login
1. **Phone**: +1234567890
2. **Password**: TestPassword123!
3. Click "Login"

### Add Task
1. Click on today's date in calendar
2. Enter task description
3. Click "Add Task"
4. Click "Complete" to mark as done
5. Click trash icon to delete

---

## 📅 Calendar Features

### Date Colors
- 🔵 Blue/Purple = Today (selected)
- ⚪ Orange dot = Has pending tasks
- ✅ Green dot = Has completed tasks  
- ⚫ Gray = Past dates (disabled)

### Navigation
- **Previous** - Go to previous month
- **Today** - Jump to current month
- **Next** - Go to next month

---

## 🔑 Password Rules
Your password needs:
- ✓ At least 8 characters
- ✓ One uppercase letter (A-Z)
- ✓ One number (0-9)
- ✓ One special character (!@#$%^&*...)

Example: `MyPassword123!`

---

## 📱 Phone Number Format
Accept formats:
- `+1234567890`
- `(123) 456-7890`
- `123-456-7890`
- `1234567890`

---

## 🛠️ Admin Panel

Create admin user:
```bash
python manage.py createsuperuser
```

Access: `http://localhost:8000/admin/`

---

## 📊 Database Structure

### Users Table
- user_id
- username  
- password (hashed)
- email

### User Profiles Table
- phone_number (unique)
- user_id (links to Users)

### Tasks Table
- task_id
- user_id (links to Users)
- task_date
- task_description
- task_status (pending/completed)

---

## ✨ Features Implemented

✅ User Registration with validation
✅ User Login with phone + password
✅ Calendar view (month display)
✅ Disable past dates
✅ Add tasks for today/future
✅ Mark tasks as completed
✅ Delete tasks
✅ User-specific task view
✅ Session management
✅ Responsive UI
✅ Error messages
✅ Admin panel

---

## 🐛 Common Issues

### Issue: "Page not found"
- Make sure server is running
- Check URL: `http://localhost:8000`

### Issue: "Database error"
- Run: `python manage.py migrate`
- Run: `python manage.py makemigrations`

### Issue: Port 8000 already in use
```bash
python manage.py runserver 8001
```
Then access: `http://localhost:8001`

---

## 📞 Support

For detailed information, read the main README.md file.

**Now you're ready to use the Task Management App!** 🚀
