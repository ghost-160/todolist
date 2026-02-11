from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('add-task/', views.add_task, name='add_task'),
    path('mark-completed/<int:task_id>/', views.mark_completed, name='mark_completed'),
    path('delete-task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('api/tasks/', views.get_tasks_for_date, name='get_tasks_for_date'),
]
