from django.urls import path
from . import views

app_name = 'goals'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.add_goal, name='add'),
    path('<int:goal_id>/', views.goal_detail, name='goal_detail'),
    path('<int:goal_id>/edit/', views.edit_goal, name='edit_goal'),
    path('<int:goal_id>/archive/', views.archive_goal, name='archive_goal'),
    path('archived/', views.archived_goals, name='archived_goals'),
    path('<int:goal_id>/reactivate/', views.reactivate_goal, name='reactivate_goal'),
    path('<int:goal_id>/export/', views.export_goal_csv, name='export_goal_csv'),
]
