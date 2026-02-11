from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime, timedelta
from calendar import monthcalendar, month_name
import json

from .forms import SignUpForm, LoginForm, TaskForm
from .models import Task, UserProfile


def signup(request):
    """Handle user signup"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Create user
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )
            
            # Create user profile with phone number
            UserProfile.objects.create(
                user=user,
                phone_number=form.cleaned_data['phone_number']
            )
            
            # Redirect to login page
            return redirect('login')
    else:
        form = SignUpForm()
    
    return render(request, 'tasks/signup.html', {'form': form})


def login_user(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            phone_number = form.cleaned_data['phone_number']
            password = form.cleaned_data['password']
            
            try:
                # Get user by phone number
                user_profile = UserProfile.objects.get(phone_number=phone_number)
                user = user_profile.user
                
                # Authenticate user
                user = authenticate(request, username=user.username, password=password)
                if user is not None:
                    login(request, user)
                    return redirect('home')
                else:
                    form.add_error(None, "Invalid phone number or password.")
            except UserProfile.DoesNotExist:
                form.add_error(None, "Invalid phone number or password.")
    else:
        form = LoginForm()
    
    return render(request, 'tasks/login.html', {'form': form})


def logout_user(request):
    """Handle user logout"""
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def home(request):
    """Display home page with calendar"""
    today = datetime.now().date()
    selected_date = request.GET.get('date')
    
    # Get year and month for calendar
    if request.GET.get('month') and request.GET.get('year'):
        month = int(request.GET.get('month'))
        year = int(request.GET.get('year'))
    else:
        month = today.month
        year = today.year
    
    # Get calendar data
    cal = monthcalendar(year, month)
    month_name_str = month_name[month]
    
    # Get tasks for the selected date or all tasks for the user
    if selected_date:
        try:
            selected_date_obj = datetime.strptime(selected_date, '%Y-%m-%d').date()
            tasks = Task.objects.filter(user=request.user, task_date=selected_date_obj)
            context_date = selected_date_obj
        except (ValueError, AttributeError):
            tasks = Task.objects.none()
            selected_date = None
            context_date = None
    else:
        tasks = Task.objects.none()
        context_date = None
    
    # Get completed tasks for visual indication
    completed_dates = Task.objects.filter(
        user=request.user,
        task_status='completed'
    ).values_list('task_date', flat=True).distinct()
    
    # Get all tasks for the month to show indicators
    month_tasks_list = Task.objects.filter(
        user=request.user,
        task_date__year=year,
        task_date__month=month
    )
    
    # Create a dict for quick lookup and lists for template easier access
    month_tasks_dict = {}
    dates_with_pending = []
    dates_with_completed = []
    
    for task in month_tasks_list:
        date_key = task.task_date.strftime('%Y-%m-%d')
        if date_key not in month_tasks_dict:
            month_tasks_dict[date_key] = {'completed': 0, 'pending': 0}
        month_tasks_dict[date_key][task.task_status] += 1
        
        if task.task_status == 'completed' and date_key not in dates_with_completed:
            dates_with_completed.append(date_key)
        elif task.task_status == 'pending' and date_key not in dates_with_pending:
            dates_with_pending.append(date_key)
    
    context = {
        'today': today,
        'month': month,
        'year': year,
        'month_name': month_name_str,
        'calendar': cal,
        'selected_date': selected_date,
        'context_date': context_date,
        'tasks': tasks,
        'completed_dates': list(completed_dates),
        'month_tasks': month_tasks_dict,
        'dates_with_pending': dates_with_pending,
        'dates_with_completed': dates_with_completed,
    }
    
    return render(request, 'tasks/home.html', context)


@login_required(login_url='login')
@require_POST
def add_task(request):
    """Add a new task"""
    date_str = request.POST.get('date')
    
    if not date_str:
        return render(request, 'tasks/home.html', {'error': 'Invalid date.'})
    
    try:
        task_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return render(request, 'tasks/home.html', {'error': 'Invalid date format.'})
    
    # Check if date is today or in the future
    if task_date < datetime.now().date():
        return redirect(f"home?date={date_str}&error=Cannot add tasks for past dates.")
    
    form = TaskForm(request.POST)
    if form.is_valid():
        task = Task.objects.create(
            user=request.user,
            task_date=task_date,
            task_description=form.cleaned_data['task_description'],
            task_status='pending'
        )
        return redirect(f"home?date={date_str}")
    else:
        return redirect(f"home?date={date_str}&error=Please enter a valid task description.")


@login_required(login_url='login')
@require_POST
def mark_completed(request, task_id):
    """Mark a task as completed"""
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.task_status = 'completed'
    task.save()
    
    return redirect(f"home?date={task.task_date}")


@login_required(login_url='login')
@require_POST
def delete_task(request, task_id):
    """Delete a task"""
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task_date = task.task_date
    task.delete()
    
    return redirect(f"home?date={task_date}")


@login_required(login_url='login')
def get_tasks_for_date(request):
    """API endpoint to get tasks for a specific date (AJAX)"""
    date_str = request.GET.get('date')
    
    if not date_str:
        return JsonResponse({'error': 'Date parameter required'}, status=400)
    
    try:
        task_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return JsonResponse({'error': 'Invalid date format'}, status=400)
    
    tasks = Task.objects.filter(user=request.user, task_date=task_date)
    
    tasks_data = [{
        'id': task.id,
        'description': task.task_description,
        'status': task.task_status,
        'completed': task.task_status == 'completed'
    } for task in tasks]
    
    return JsonResponse({
        'date': date_str,
        'tasks': tasks_data,
        'count': tasks.count()
    })
