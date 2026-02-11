from django.db import models
from django.contrib.auth.models import User
from datetime import datetime


class Task(models.Model):
    """Model for storing user tasks"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    task_date = models.DateField(help_text="Date for which the task is scheduled")
    task_description = models.TextField(max_length=500, help_text="Description of the task")
    task_status = models.CharField(
        max_length=20, 
        choices=STATUS_CHOICES, 
        default='pending',
        help_text="Status of the task"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-task_date', '-created_at']
        db_table = 'tasks'
        
    def __str__(self):
        return f"{self.task_description[:30]} - {self.task_date}"
    
    def is_marked_completed(self):
        """Check if task is completed"""
        return self.task_status == 'completed'


class UserProfile(models.Model):
    """Extended user profile with phone number"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone_number = models.CharField(max_length=20, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_profiles'
    
    def __str__(self):
        return f"{self.user.username} - {self.phone_number}"
