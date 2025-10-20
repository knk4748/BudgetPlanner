from django import forms
from .models import Contribution

class DateInput(forms.DateInput):
    """Custom DateInput widget with HTML5 date input type."""
    input_type = 'date'

class ContributionForm(forms.ModelForm):
    """Form for creating and editing contributions."""
    
    class Meta:
        model = Contribution
        fields = ['amount', 'date', 'note']
        widgets = {
            'date': DateInput(),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Tailwind CSS classes to form fields
        for field_name in self.fields:
            self.fields[field_name].widget.attrs['class'] = 'mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-green-500 focus:ring focus:ring-green-500 focus:ring-opacity-50'
        
    def clean_amount(self):
        """Validate that amount is positive."""
        amount = self.cleaned_data.get('amount')
        if amount is not None and amount <= 0:
            raise forms.ValidationError("Contribution amount must be greater than zero.")
        return amount
