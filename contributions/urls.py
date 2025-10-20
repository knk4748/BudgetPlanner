from django.urls import path
from . import views

app_name = 'contributions'

urlpatterns = [
    path('add/<int:goal_id>/', views.add_contribution, name='add_contribution'),
    path('edit/<int:contribution_id>/', views.edit_contribution, name='edit_contribution'),
    path('delete/<int:contribution_id>/', views.delete_contribution, name='delete_contribution'),
]
