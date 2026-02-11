from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
import re


class SignUpForm(forms.Form):
    """Form for user registration"""
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter username',
            'autocomplete': 'off'
        }),
        help_text='150 characters or fewer. Letters, digits and @/./+/-/_ only.'
    )
    phone_number = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter phone number (e.g., +1234567890)',
            'type': 'tel'
        })
    )
    password = forms.CharField(
        max_length=128,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password'
        }),
        help_text='Minimum 8 characters. Must contain at least one uppercase letter, one digit, and one special character.'
    )
    confirm_password = forms.CharField(
        max_length=128,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm password'
        })
    )
    
    def clean_username(self):
        """Validate username"""
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exists():
            raise ValidationError("Username already exists. Please choose a different one.")
        return username
    
    def clean_phone_number(self):
        """Validate phone number"""
        phone_number = self.cleaned_data.get('phone_number')
        
        # Check if phone number already exists
        from .models import UserProfile
        if UserProfile.objects.filter(phone_number=phone_number).exists():
            raise ValidationError("Phone number already registered. Please use a different one.")
        
        # Basic phone number validation (allow digits, +, -, (), spaces)
        if not re.match(r'^\+?[1-9]\d{1,14}$|^(\+\d{1,3})?[\s\-\(\)]?\d{1,4}[\s\-\(\)]?\d{1,4}[\s\-\(\)]?\d{1,9}$', 
                       phone_number.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')):
            raise ValidationError("Please enter a valid phone number.")
        
        return phone_number
    
    def clean_password(self):
        """Validate password strength"""
        password = self.cleaned_data.get('password')
        
        if len(password) < 8:
            raise ValidationError("Password must be at least 8 characters long.")
        
        if not re.search(r'[A-Z]', password):
            raise ValidationError("Password must contain at least one uppercase letter.")
        
        if not re.search(r'[0-9]', password):
            raise ValidationError("Password must contain at least one digit.")
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise ValidationError("Password must contain at least one special character (!@#$%^&*(),.?\":{}|<>).")
        
        return password
    
    def clean(self):
        """Validate form data"""
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        
        if password and confirm_password and password != confirm_password:
            raise ValidationError("Passwords do not match. Please try again.")
        
        return cleaned_data


class LoginForm(forms.Form):
    """Form for user login"""
    phone_number = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter phone number',
            'type': 'tel',
            'autocomplete': 'off'
        })
    )
    password = forms.CharField(
        max_length=128,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter password',
            'autocomplete': 'current-password'
        })
    )


class TaskForm(forms.Form):
    """Form for creating/editing tasks"""
    task_description = forms.CharField(
        max_length=500,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Enter task description',
            'rows': 3,
            'maxlength': '500'
        })
    )
    
    def clean_task_description(self):
        """Validate task description"""
        task_description = self.cleaned_data.get('task_description')
        if not task_description or not task_description.strip():
            raise ValidationError("Task description cannot be empty.")
        return task_description.strip()
