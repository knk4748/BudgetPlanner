from django import forms
from .models import Goal

class DateInput(forms.DateInput):
    """Custom DateInput widget with HTML5 date input type."""
    input_type = 'date'

class GoalForm(forms.ModelForm):
    """Form for creating and editing goals."""
    
    class Meta:
        model = Goal
        fields = ['name', 'description', 'target_amount', 'currency', 'target_date']
        widgets = {
            'target_date': DateInput(),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Tailwind CSS classes to form fields
        for field_name in self.fields:
            self.fields[field_name].widget.attrs['class'] = 'mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-green-500 focus:ring focus:ring-green-500 focus:ring-opacity-50'
        
    def clean_target_amount(self):
        """Validate that target amount is positive."""
        amount = self.cleaned_data.get('target_amount')
        if amount is not None and amount <= 0:
            raise forms.ValidationError("Target amount must be greater than zero.")
        return amount
        
    def clean_target_date(self):
        """Validate that target date is in the future."""
        date = self.cleaned_data.get('target_date')
        if date:
            from django.utils import timezone
            if date < timezone.now().date():
                raise forms.ValidationError("Target date cannot be in the past.")
        return date
