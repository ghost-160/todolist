# Testing Guide - Task Management Application

Complete guide for testing all features of the Task Management Web Application.

---

## Table of Contents
1. [Setup for Testing](#setup-for-testing)
2. [Feature Testing](#feature-testing)
3. [Edge Cases](#edge-cases)
4. [Security Testing](#security-testing)
5. [Performance Testing](#performance-testing)

---

## Setup for Testing

### 1. Start the Server
```bash
cd D:\todolist\todolist
python manage.py runserver
```

### 2. Load Test Data (Optional)
```bash
cd D:\todolist
python load_test_data.py
```

### 3. Access Application
Open browser: `http://localhost:8000`

---

## Feature Testing

### ✅ Authentication Tests

#### Test 1: Sign Up with Valid Data
**Steps:**
1. Click "Sign up here" on login page
2. Enter:
   - Username: `testuser123`
   - Phone: `+1234567890`
   - Password: `ValidPass123!`
   - Confirm: `ValidPass123!`
3. Click "Create Account"

**Expected Result:**
- Account created successfully
- Redirected to login page
- Success message displayed

#### Test 2: Sign Up with Duplicate Username
**Steps:**
1. Try to sign up with an existing username
2. Fill in other fields correctly
3. Click "Create Account"

**Expected Result:**
- Error: "Username already exists"
- Form is redisplayed
- Other fields retain data

#### Test 3: Sign Up with Duplicate Phone Number
**Steps:**
1. Try to sign up with an existing phone number
2. Enter new username
3. Click "Create Account"

**Expected Result:**
- Error: "Phone number already registered"
- Form is redisplayed

#### Test 4: Sign Up with Weak Password
**Steps:**
1. Enter password: `weak`
2. Click "Create Account"

**Expected Result:**
- Error message showing password requirements:
  - ✓ At least 8 characters
  - ✓ One uppercase letter
  - ✓ One digit
  - ✓ One special character

#### Test 5: Sign Up with Non-Matching Passwords
**Steps:**
1. Password: `ValidPass123!`
2. Confirm: `ValidPass456!`
3. Click "Create Account"

**Expected Result:**
- Error: "Passwords do not match"

#### Test 6: Login with Correct Credentials
**Steps:**
1. Phone: `+1234567890`
2. Password: `ValidPass123!`
3. Click "Login"

**Expected Result:**
- Logged in successfully
- Redirected to home page
- Username displayed in navbar

#### Test 7: Login with Wrong Phone Number
**Steps:**
1. Phone: `+9999999999` (non-existent)
2. Password: `ValidPass123!`
3. Click "Login"

**Expected Result:**
- Error: "Invalid phone number or password"
- Stay on login page

#### Test 8: Login with Wrong Password
**Steps:**
1. Phone: `+1234567890`
2. Password: `WrongPassword123!`
3. Click "Login"

**Expected Result:**
- Error: "Invalid phone number or password"
- Stay on login page

#### Test 9: Logout
**Steps:**
1. Click "Logout" in navbar
2. Or access `/tasks/logout/`

**Expected Result:**
- Session cleared
- Redirected to login page
- Cannot access home page without logging in

---

### ✅ Calendar Tests

#### Test 10: View Calendar for Current Month
**Steps:**
1. Login to application
2. Observe calendar

**Expected Result:**
- Current month displayed
- Today's date highlighted in blue/purple
- Navigation buttons shown (Previous, Today, Next)

#### Test 11: Navigate to Previous Month
**Steps:**
1. Click "Previous" button
2. Repeat 3-4 times

**Expected Result:**
- Month changes correctly
- Calendar updates with correct dates
- Past dates are grayed out

#### Test 12: Navigate to Next Month
**Steps:**
1. Click "Next" button
2. Click it multiple times

**Expected Result:**
- Month changes forward
- All dates are clickable (no past dates in future month)
- Calendar displays correctly

#### Test 13: Navigate Back to Today
**Steps:**
1. Navigate to different month
2. Click "Today" button

**Expected Result:**
- Returns to current month
- Today's date is highlighted

#### Test 14: View Past Dates
**Steps:**
1. Check dates before today's date
2. Try to click on a past date

**Expected Result:**
- Past dates appear grayed out
- Past dates are not clickable
- Tooltip: "Past dates cannot have tasks"

---

### ✅ Task Management Tests

#### Test 15: Add Task for Today
**Steps:**
1. Click on today's date (highlighted in blue)
2. Enter task description: "Complete project documentation"
3. Click "Add Task"

**Expected Result:**
- Task appears in task list below
- Task status shows "Pending"
- Complete button available
- Task indicator appears on calendar

#### Test 16: Add Task for Future Date
**Steps:**
1. Click on a date 5 days in the future
2. Enter description: "Meeting with team"
3. Click "Add Task"

**Expected Result:**
- Task created for correct date
- Task displayed with pending status
- Calendar indicator updated

#### Test 17: Try to Add Empty Task
**Steps:**
1. Select a date
2. Leave description empty
3. Click "Add Task"

**Expected Result:**
- Error message displayed
- Form is not submitted

#### Test 18: Add Long Task Description
**Steps:**
1. Select a date
2. Enter 500+ character description
3. Try to submit

**Expected Result:**
- Character counter shows max limit (500)
- Cannot exceed limit
- Validates at 500 characters

#### Test 19: Mark Task as Completed
**Steps:**
1. Add a task with status "Pending"
2. Click "Complete" button

**Expected Result:**
- Task status changes to "Completed"
- Task appears with strikethrough
- Green checkmark indicator shown
- Complete button disappears

#### Test 20: Delete Task
**Steps:**
1. Click trash/delete icon on a task
2. Confirm in dialog if shown

**Expected Result:**
- Task is removed from list
- Task no longer appears on calendar
- Confirmation message shown

#### Test 21: View Multiple Tasks on One Date
**Steps:**
1. Add 3-4 tasks for the same date
2. Select that date

**Expected Result:**
- All tasks displayed
- Each task has complete/delete buttons
- All tasks are visible and accessible

#### Test 22: Switch Between Different Dates
**Steps:**
1. Select a date (Day A)
2. Add tasks
3. Select different date (Day B)
4. Add tasks
5. Return to Day A

**Expected Result:**
- Day A shows only its tasks
- Day B shows only its tasks
- No task mixing between dates

---

### ✅ User Data Isolation Tests

#### Test 23: User-Specific Task View
**Steps:**
1. Login as first user
2. Create tasks
3. Logout
4. Login as second user
5. Check calendar

**Expected Result:**
- Second user sees only their tasks
- First user's tasks not visible
- Each user isolated

#### Test 24: Cannot Access Other User's Tasks
**Steps:**
1. Create task as User A
2. Get the task ID from database/URL
3. Logout and login as User B
4. Try to delete User A's task via direct URL

**Expected Result:**
- Access denied / error message
- Task not deleted
- Security enforced

---

### ✅ Navigation Tests

#### Test 25: Signup → Login → Home Flow
**Steps:**
1. Start at signup page
2. Create account
3. Auto-redirect to login page
4. Login with new credentials
5. Verify on home page

**Expected Result:**
- Smooth flow through all pages
- No manual redirects needed
- Landing on correct page

#### Test 26: Login Redirect
**Steps:**
1. Try to access `/` without logging in
2. Observe redirect

**Expected Result:**
- Redirected to `/tasks/login/`
- Login page displayed

#### Test 27: Logout and Redirect
**Steps:**
1. Click Logout
2. Try to access home page

**Expected Result:**
- Redirected to login page
- Session cleared
- Cannot access protected pages

---

## Edge Cases

### Test 28: Leap Year Handling
**Test Date:** February 29 (leap year)
1. Set system date to February 29 (if applicable)
2. Test task creation and calendar display

### Test 29: Month Boundaries
**Test Cases:**
1. Last day of month → Next month start
2. Last day of year (Dec 31) → Next year (Jan 1)

### Test 30: Handling Special Characters in Task
**Steps:**
1. Add task with: `<script>alert('xss')</script>`
2. Verify task displays as text

**Expected Result:**
- Special characters are escaped
- No script execution
- Task displays safely

### Test 31: Unicode Character Support
**Steps:**
1. Add task with: `Task with émojis 🎯🚀✅`
2. Verify display

**Expected Result:**
- Unicode characters displayed correctly
- No encoding issues

### Test 32: Very Long Username
**Steps:**
1. Try to create username with 200+ characters
2. Check validation

**Expected Result:**
- Error: Username limited to 150 characters
- Form validation enforced

---

## Security Testing

### Test 33: SQL Injection Prevention
**Steps:**
1. In any form field, enter: `' OR '1'='1`
2. Try to submit

**Expected Result:**
- Treated as string input
- No SQL injection
- Form validation works

### Test 34: XSS Protection
**Steps:**
1. Add task: `<img src=x onerror="alert('XSS')">`
2. View the task

**Expected Result:**
- HTML is escaped
- No JavaScript execution
- Task displays as text

### Test 35: CSRF Protection
**Steps:**
1. Try to submit form without CSRF token
2. Use browser dev tools to remove CSRF token

**Expected Result:**
- Error: CSRF token missing
- Form not processed
- Security enforced

### Test 36: Password Storage
**Steps:**
1. Access database: `sqlite3 db.sqlite3`
2. Query: `SELECT password FROM auth_user WHERE username='testuser'`

**Expected Result:**
- Password is hashed (starts with `pbkdf2_sha256$`)
- Password is NOT stored in plain text
- Cannot be reversed

### Test 37: Session Security
**Steps:**
1. Login
2. Check browser cookies
3. Try to use old session after logout

**Expected Result:**
- Session ID is random/secure
- Session cleared after logout
- Old session not usable

---

## Performance Testing

### Test 38: Load Multiple Tasks
**Steps:**
1. Create 100+ tasks for a user
2. Login and navigate calendar
3. Select dates with many tasks

**Expected Result:**
- Page loads within reasonable time (< 2 seconds)
- No lag or freezing
- All tasks displayed

### Test 39: Calendar Navigation Speed
**Steps:**
1. Navigate between months 10+ times
2. Measure response time

**Expected Result:**
- Smooth navigation
- No noticeable delay
- Calendar renders quickly

### Test 40: Concurrent User Access
**Steps:**
1. Open two browser windows
2. Login with different users
3. Perform tasks simultaneously
4. Check data consistency

**Expected Result:**
- Each user isolated
- No data corruption
- No race conditions

---

## Browser Compatibility

### Test 41: Cross-Browser Testing
**Test Browsers:**
- Chrome/Chromium ✓
- Firefox ✓
- Edge ✓
- Safari (if Mac available)

**Test Steps:**
1. Test signup, login, calendar
2. Test task operations
3. Test responsive design

**Expected Result:**
- Same functionality in all browsers
- Responsive design works
- Styles render correctly

### Test 42: Mobile Responsiveness
**Steps:**
1. Use DevTools to view mobile (375px width)
2. Test all features on mobile
3. Check touch interactions

**Expected Result:**
- Layout adapts to mobile
- Touch-friendly buttons
- No horizontal scrolling
- Calendar readable on small screens

---

## Test Completion Checklist

- [ ] All 42 tests executed
- [ ] No critical failures
- [ ] Edge cases handled
- [ ] Security verified
- [ ] Performance acceptable
- [ ] Mobile responsive
- [ ] Cross-browser compatible
- [ ] Error messages clear
- [ ] Data persists correctly
- [ ] User isolation maintained

---

## Bug Report Template

If you find an issue, document it with:

```
**Title**: [Brief description]
**Severity**: Critical / High / Medium / Low
**Steps to Reproduce**:
1. Step 1
2. Step 2
3. Step 3

**Expected Result**: What should happen
**Actual Result**: What actually happens
**Screenshots**: [If applicable]
**Browser/Device**: [Where it occurs]
**Reproducibility**: Always / Sometimes / Rarely
```

---

## Performance Benchmarks

### Current Target Metrics
- Page load: < 1 second
- Calendar navigation: < 500ms
- Task creation: < 1 second
- UI response: < 100ms

---

**Testing Completed By**: _______________
**Date**: _______________
**Notes**: _______________

---

**If all tests pass, the application is ready for deployment!** 🚀
