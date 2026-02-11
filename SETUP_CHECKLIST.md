# Developer Setup Checklist

Quick checklist to verify your Task Management application is set up and working correctly.

---

## Pre-Setup Requirements
- [ ] Python 3.8+ installed
- [ ] Visual Studio Code (or preferred IDE)
- [ ] Git installed (optional, for version control)
- [ ] 500 MB+ free disk space

---

## Installation & Setup

### Step 1: Navigate to Project
```bash
cd D:\todolist\todolist
```
- [ ] Command ran successfully
- [ ] You're in the correct directory

### Step 2: Database Setup
```bash
python manage.py migrate
```
- [ ] All migrations applied successfully
- [ ] No error messages
- [ ] `db.sqlite3` file created

### Step 3: Start Development Server
```bash
python manage.py runserver
```
- [ ] Server started without errors
- [ ] Output mentions "http://0.0.0.0:8000/"
- [ ] No listening on port conflicts

### Step 4: Access Application
Open browser: `http://localhost:8000`
- [ ] Login page displayed
- [ ] Page loads without errors
- [ ] Styling looks correct (blue/purple gradient)

---

## Feature Verification

### Authentication Features
- [ ] Sign up page accessible
- [ ] Can create account with valid data
- [ ] Reject duplicate username
- [ ] Reject duplicate phone number
- [ ] Reject weak passwords
- [ ] Reject non-matching passwords
- [ ] Auto-redirect to login after signup
- [ ] Can login with correct credentials
- [ ] Reject login with wrong credentials
- [ ] Logout works and clears session
- [ ] Cannot access home without login

### Calendar Features
- [ ] Calendar displays correctly
- [ ] Current month shown
- [ ] Navigation buttons work (Previous/Today/Next)
- [ ] Today's date highlighted
- [ ] Past dates are grayed out
- [ ] Cannot click past dates
- [ ] Can click today and future dates
- [ ] Calendar responsive on mobile

### Task Features
- [ ] Can add task for today
- [ ] Can add task for future date
- [ ] Cannot add task for past date
- [ ] Task description appears in list
- [ ] Can mark task as completed
- [ ] Can delete task
- [ ] Task indicators show on calendar
- [ ] Multiple tasks per date work
- [ ] Tasks user-specific (verified with multiple accounts)

### UI/UX Features
- [ ] Navigation bar displays
- [ ] Username shown in navbar
- [ ] Logout button available
- [ ] Forms have validation messages
- [ ] Error messages are clear
- [ ] Mobile design is responsive
- [ ] All text readable
- [ ] All buttons/links clickable
- [ ] Proper spacing and styling

---

## Database Verification

### Option 1: Using Django Shell
```bash
python manage.py shell
```
Then in Python shell:
```python
from django.contrib.auth.models import User
from tasks.models import Task, UserProfile

# Check users created
print(User.objects.count())

# Check tasks created
print(Task.objects.count())

# Check user profiles
print(UserProfile.objects.count())
```
- [ ] User count > 0
- [ ] Can query database
- [ ] No errors returned

### Option 2: Using SQLite Browser
```bash
# Windows
sqlite3 db.sqlite3
```
Then check tables:
```sql
.tables
SELECT COUNT(*) FROM auth_user;
SELECT COUNT(*) FROM tasks_task;
SELECT COUNT(*) FROM tasks_userprofile;
```
- [ ] All tables exist
- [ ] Tables contain data
- [ ] No corrupt database

---

## Optional: Load Test Data

### Create Test Users and Tasks
```bash
cd D:\todolist
python load_test_data.py
```
- [ ] Script runs without errors
- [ ] Test users created
- [ ] Test tasks created
- [ ] Message: "Test Data Loaded Successfully!"

### Test with Sample Data
- [ ] Can login as john_doe
- [ ] Can see john_doe's tasks on calendar
- [ ] Tasks are visible and functional
- [ ] Each user sees only their tasks

---

## File Structure Verification

Verify these files/folders exist:
- [ ] `manage.py`
- [ ] `db.sqlite3`
- [ ] `todolist/settings.py`
- [ ] `todolist/urls.py`
- [ ] `tasks/models.py`
- [ ] `tasks/views.py`
- [ ] `tasks/forms.py`
- [ ] `tasks/urls.py`
- [ ] `tasks/templates/tasks/base.html`
- [ ] `tasks/templates/tasks/signup.html`
- [ ] `tasks/templates/tasks/login.html`
- [ ] `tasks/templates/tasks/home.html`
- [ ] `tasks/migrations/0001_initial.py`

---

## Common Issues & Solutions

### Issue: "Python not found"
- Solution: Install Python 3.8+ from python.org
- Verify: `python --version`

### Issue: "ModuleNotFoundError: No module named 'django'"
- Solution: `pip install django==5.0.0`
- Verify: `pip list | grep Django`

### Issue: "Port 8000 already in use"
- Solution: `python manage.py runserver 8001`
- Or kill existing process

### Issue: "Database is locked"
- Solution: Delete `db.sqlite3` and run `python manage.py migrate`

### Issue: "Templates not found"
- Solution: Verify `TEMPLATES['DIRS']` in settings.py
- Check file paths are correct

### Issue: "No migrations detected"
- Solution: Create migrations folder in tasks/
- Run: `python manage.py makemigrations`
- Run: `python manage.py migrate`

---

## Performance Checks

Test with 100+ tasks:
- [ ] Page loads in < 2 seconds
- [ ] No timeout errors
- [ ] Calendar renders properly
- [ ] Task list displays all items
- [ ] No memory leaks
- [ ] Responsive even with many tasks

---

## Security Verification

- [ ] Passwords are hashed in database (not plaintext)
- [ ] Cannot access pages without login
- [ ] CSRF tokens on all forms
- [ ] Session clears on logout
- [ ] Users see only their data

---

## Browser Compatibility Check

Test in multiple browsers:
- [ ] Chrome/Chromium
- [ ] Firefox
- [ ] Edge
- [ ] Safari (if available)

For each browser:
- [ ] Page loads correctly
- [ ] All features work
- [ ] Styling is consistent
- [ ] Responsive design works

---

## Mobile Responsiveness

Using DevTools mobile view (375px width):
- [ ] Calendar is readable
- [ ] Buttons are touch-friendly
- [ ] Forms are usable
- [ ] No horizontal scrolling
- [ ] Text is readable
- [ ] No layout breaks

---

## Documentation Review

Verify you have read:
- [ ] README.md - Main documentation
- [ ] QUICKSTART.md - Quick setup
- [ ] BUILD_SUMMARY.md - What was built
- [ ] DEPLOYMENT.md - For production
- [ ] COMMANDS.md - Common commands
- [ ] TESTING.md - Test procedures

---

## Final Verification

- [ ] Server is running without errors
- [ ] Can signup with valid data
- [ ] Can login with created account
- [ ] Can add/complete/delete tasks
- [ ] Calendar works correctly
- [ ] No console errors
- [ ] No database errors
- [ ] UI looks professional
- [ ] All documentation is readable
- [ ] Ready to start developing/deploying

---

## Next Steps

### For Development
1. Make code modifications as needed
2. Test changes thoroughly
3. Run tests: `python manage.py test`
4. Check code style
5. Document changes

### For Deployment
1. Follow DEPLOYMENT.md guide
2. Configure production settings
3. Set up PostgreSQL database
4. Get SSL certificate
5. Deploy to chosen platform

### For Testing
1. Follow TESTING.md guide
2. Run all 42 test cases
3. Document results
4. Report any issues

### For Production
1. Set DEBUG = False
2. Generate new SECRET_KEY
3. Configure ALLOWED_HOSTS
4. Set up monitoring
5. Enable regular backups

---

## Support Resources

| Need | Resource |
|------|----------|
| Quick help | QUICKSTART.md |
| Commands | COMMANDS.md |
| Testing | TESTING.md |
| Deployment | DEPLOYMENT.md |
| Architecture | BUILD_SUMMARY.md |
| Full docs | README.md |

---

## Sign-Off

**Developer Name**: _______________
**Date**: _______________
**Task**: _______________  Setup Verified _______________  Issues Found _______________

**Notes**:
```
_______________________________________________________________
_______________________________________________________________
_______________________________________________________________
```

---

✅ **Setup Complete!**

Your Task Management application is ready to use. Start the server with:
```bash
cd D:\todolist\todolist
python manage.py runserver
```

Then access: `http://localhost:8000`

**Enjoy!** 🚀
