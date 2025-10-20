from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.db import models
import csv
from django.utils import timezone
from .models import Goal
from .forms import GoalForm
from contributions.forms import ContributionForm

@login_required
def dashboard(request):
    """Display the user's dashboard with all active goals."""
    active_goals = Goal.objects.filter(user=request.user, is_archived=False).order_by('-created_at')
    
    context = {
        'active_goals': active_goals,
    }
    return render(request, 'goals/dashboard.html', context)

@login_required
def goal_detail(request, goal_id):
    """Display detailed information about a specific goal."""
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)
    contribution_form = ContributionForm()
    
    # Get the last 6 months of contributions for chart
    six_months_ago = timezone.now().date().replace(day=1)
    months_data = []
    
    for _ in range(6):
        six_months_ago = six_months_ago.replace(day=1)
        if six_months_ago.month == 1:
            prev_month = six_months_ago.replace(year=six_months_ago.year-1, month=12)
        else:
            prev_month = six_months_ago.replace(month=six_months_ago.month-1)
        six_months_ago = prev_month
        
        # Get sum of contributions for this month
        month_contributions = goal.contributions.filter(
            date__year=six_months_ago.year,
            date__month=six_months_ago.month
        ).aggregate(total=models.Sum('amount'))['total'] or 0
        
        months_data.append({
            'month': six_months_ago.strftime('%b %Y'),
            'amount': float(month_contributions)
        })
    
    # Reverse to show chronological order
    months_data.reverse()
    
    context = {
        'goal': goal,
        'contribution_form': contribution_form,
        'months_data': months_data,
        'estimate_months': goal.estimate_months_to_target(),
        'required_monthly': goal.required_monthly_saving(),
    }
    return render(request, 'goals/goal_detail.html', context)

@login_required
def add_goal(request):
    """Create a new goal."""
    if request.method == 'POST':
        form = GoalForm(request.POST)
        if form.is_valid():
            # Create goal but don't save to DB yet
            new_goal = form.save(commit=False)
            # Add user
            new_goal.user = request.user
            # Now save
            new_goal.save()
            messages.success(request, f'Goal "{new_goal.name}" created successfully!')
            return redirect('goals:goal_detail', goal_id=new_goal.id)
    else:
        form = GoalForm()
    
    return render(request, 'goals/goal_form.html', {'form': form, 'title': 'Add Goal'})

@login_required
def edit_goal(request, goal_id):
    """Edit an existing goal."""
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)
    
    if request.method == 'POST':
        form = GoalForm(request.POST, instance=goal)
        if form.is_valid():
            form.save()
            messages.success(request, f'Goal "{goal.name}" updated successfully!')
            return redirect('goals:goal_detail', goal_id=goal.id)
    else:
        form = GoalForm(instance=goal)
    
    return render(request, 'goals/goal_form.html', {'form': form, 'title': 'Edit Goal', 'goal': goal})

@login_required
def archive_goal(request, goal_id):
    """Archive a goal (mark as completed/inactive)."""
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)
    
    if request.method == 'POST':
        goal.is_archived = True
        goal.save()
        messages.success(request, f'Goal "{goal.name}" has been archived.')
        return redirect('goals:dashboard')
    
    return render(request, 'goals/archive_goal_confirm.html', {'goal': goal})

@login_required
def archived_goals(request):
    """Display the user's archived goals."""
    goals = Goal.objects.filter(user=request.user, is_archived=True).order_by('-created_at')
    
    context = {
        'archived_goals': goals,
    }
    return render(request, 'goals/archived_goals.html', context)

@login_required
def reactivate_goal(request, goal_id):
    """Reactivate an archived goal."""
    goal = get_object_or_404(Goal, id=goal_id, user=request.user, is_archived=True)
    
    if request.method == 'POST':
        goal.is_archived = False
        goal.save()
        messages.success(request, f'Goal "{goal.name}" has been reactivated.')
        return redirect('goals:goal_detail', goal_id=goal.id)
    
    return render(request, 'goals/reactivate_goal_confirm.html', {'goal': goal})

@login_required
def export_goal_csv(request, goal_id):
    """Export goal contributions as CSV."""
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)
    
    # Create HTTP response with CSV content type
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = f'attachment; filename="{goal.name}_contributions.csv"'
    
    # Create CSV writer
    writer = csv.writer(response)
    writer.writerow(['Date', 'Amount', 'Note'])
    
    # Add data
    contributions = goal.contributions.all().order_by('-date')
    for contribution in contributions:
        writer.writerow([
            contribution.date.strftime('%Y-%m-%d'), 
            contribution.amount,
            contribution.note
        ])
    
    return response
