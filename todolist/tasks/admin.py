from django.contrib import admin

# Register models here
from .models import Task, UserProfile

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'task_date', 'task_description', 'task_status', 'created_at')
    list_filter = ('task_status', 'task_date', 'created_at')
    search_fields = ('task_description', 'user__username')
    ordering = ('-created_at',)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'phone_number', 'created_at')
    search_fields = ('phone_number', 'user__username')
    ordering = ('-created_at',)
