from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from goals.models import Goal
from .models import Contribution
from .forms import ContributionForm

@login_required
def add_contribution(request, goal_id):
    """Add a contribution to a goal."""
    goal = get_object_or_404(Goal, id=goal_id, user=request.user)
    
    if request.method == 'POST':
        form = ContributionForm(request.POST)
        if form.is_valid():
            contribution = form.save(commit=False)
            contribution.goal = goal
            contribution.save()
            messages.success(request, f'Contribution of {goal.currency} {contribution.amount} added successfully!')
            return redirect('goals:goal_detail', goal_id=goal.id)
    else:
        form = ContributionForm()
    
    context = {
        'form': form,
        'goal': goal,
    }
    return render(request, 'contributions/contribution_form.html', context)

@login_required
def edit_contribution(request, contribution_id):
    """Edit an existing contribution."""
    contribution = get_object_or_404(Contribution, id=contribution_id)
    
    # Check if the user owns the contribution via the goal
    if contribution.goal.user != request.user:
        return HttpResponseForbidden("You don't have permission to edit this contribution.")
    
    if request.method == 'POST':
        form = ContributionForm(request.POST, instance=contribution)
        if form.is_valid():
            form.save()
            messages.success(request, 'Contribution updated successfully!')
            return redirect('goals:goal_detail', goal_id=contribution.goal.id)
    else:
        form = ContributionForm(instance=contribution)
    
    context = {
        'form': form,
        'contribution': contribution,
        'goal': contribution.goal,
    }
    return render(request, 'contributions/contribution_form.html', context)

@login_required
def delete_contribution(request, contribution_id):
    """Delete a contribution."""
    contribution = get_object_or_404(Contribution, id=contribution_id)
    
    # Check if the user owns the contribution via the goal
    if contribution.goal.user != request.user:
        return HttpResponseForbidden("You don't have permission to delete this contribution.")
    
    goal_id = contribution.goal.id
    
    if request.method == 'POST':
        contribution.delete()
        messages.success(request, 'Contribution deleted successfully!')
        return redirect('goals:goal_detail', goal_id=goal_id)
    
    context = {
        'contribution': contribution,
    }
    return render(request, 'contributions/delete_contribution_confirm.html', context)
