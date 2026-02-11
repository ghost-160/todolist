#!/usr/bin/env python
"""
Script to create test data for the Task Management application.
Run this from the main todolist directory.

Usage: python load_test_data.py
"""

import os
import django
import sys
from datetime import datetime, timedelta
from django.contrib.auth.models import User

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'todolist.settings')
django.setup()

from tasks.models import UserProfile, Task


def create_test_users():
    """Create test users"""
    test_users = [
        {
            'username': 'john_doe',
            'phone': '+1234567890',
            'password': 'TestPassword123!'
        },
        {
            'username': 'jane_smith',
            'phone': '+9876543210',
            'password': 'SecurePass456!'
        },
        {
            'username': 'bob_wilson',
            'phone': '+5555555555',
            'password': 'MyPassword789!'
        }
    ]
    
    created_users = []
    for user_data in test_users:
        try:
            user = User.objects.create_user(
                username=user_data['username'],
                password=user_data['password']
            )
            UserProfile.objects.create(
                user=user,
                phone_number=user_data['phone']
            )
            created_users.append(user)
            print(f"✓ Created user: {user_data['username']} (Phone: {user_data['phone']})")
        except Exception as e:
            print(f"✗ Error creating user {user_data['username']}: {str(e)}")
    
    return created_users


def create_test_tasks(users):
    """Create test tasks for users"""
    today = datetime.now().date()
    
    task_descriptions = [
        "Complete project documentation",
        "Review pull requests",
        "Update user profile",
        "Fix login validation",
        "Optimize database queries",
        "Write unit tests",
        "Deploy to staging",
        "Meeting with stakeholders",
        "Code review for team members",
        "Plan next sprint"
    ]
    
    created_count = 0
    
    for user in users:
        for i in range(15):
            # Create tasks for 15 different dates (today + 14 days)
            task_date = today + timedelta(days=i)
            description = task_descriptions[i % len(task_descriptions)]
            
            # Randomly mark some tasks as completed
            status = 'completed' if (i + user.id) % 3 == 0 else 'pending'
            
            try:
                Task.objects.create(
                    user=user,
                    task_date=task_date,
                    task_description=f"{description} - {task_date.strftime('%B %d')}",
                    task_status=status
                )
                created_count += 1
            except Exception as e:
                print(f"✗ Error creating task: {str(e)}")
    
    print(f"✓ Created {created_count} tasks across all users")


def main():
    """Main function"""
    print("\n" + "="*50)
    print("Task Management - Test Data Loader")
    print("="*50 + "\n")
    
    # Delete existing test data (optional)
    print("Checking for existing data...")
    existing_users = User.objects.filter(
        username__in=['john_doe', 'jane_smith', 'bob_wilson']
    ).count()
    
    if existing_users > 0:
        response = input(f"Found {existing_users} test user(s). Delete them? (y/n): ")
        if response.lower() == 'y':
            User.objects.filter(
                username__in=['john_doe', 'jane_smith', 'bob_wilson']
            ).delete()
            print("✓ Deleted existing test users\n")
    
    # Create test users
    print("Creating test users...")
    users = create_test_users()
    
    if users:
        # Create test tasks
        print("\nCreating test tasks...")
        create_test_tasks(users)
        
        print("\n" + "="*50)
        print("Test Data Loaded Successfully!")
        print("="*50)
        print("\nTest Credentials:")
        print("-" * 50)
        credentials = [
            ('john_doe', '+1234567890', 'TestPassword123!'),
            ('jane_smith', '+9876543210', 'SecurePass456!'),
            ('bob_wilson', '+5555555555', 'MyPassword789!')
        ]
        
        for username, phone, password in credentials:
            print(f"Username: {username}")
            print(f"Phone: {phone}")
            print(f"Password: {password}")
            print("-" * 50)
        
        print("\nYou can now login with any of the above credentials.")
        print("Visit http://localhost:8000 to test the application!\n")
    else:
        print("\n✗ No test users were created. Please check the errors above.")


if __name__ == '__main__':
    main()
