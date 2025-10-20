import math
from django.db import models
from django.conf import settings

class Goal(models.Model):
    """Model representing a savings goal."""
    CURRENCY_CHOICES = [
        ('INR', 'Indian Rupee'),
        ('USD', 'US Dollar'),
        ('EUR', 'Euro'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='goals')
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    target_amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='INR')
    target_date = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_archived = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} ({self.currency} {self.target_amount})"
    
    @property
    def saved_amount(self):
        """Calculate the total amount saved towards this goal."""
        return self.contributions.aggregate(models.Sum('amount'))['amount__sum'] or 0
    
    @property
    def progress_percentage(self):
        """Calculate the percentage of progress towards the goal."""
        if float(self.target_amount) == 0:
            return 0
        return min(100, (float(self.saved_amount) / float(self.target_amount)) * 100)
    
    @property
    def remaining_amount(self):
        """Calculate the remaining amount to reach the goal."""
        return max(0, float(self.target_amount) - float(self.saved_amount))
    
    @property
    def progress_color(self):
        """Return color based on progress percentage."""
        if self.progress_percentage < 40:
            return "red"
        elif self.progress_percentage < 80:
            return "yellow"
        else:
            return "green"
    
    def avg_monthly_savings(self, months=3):
        """Calculate average monthly savings over the specified number of months."""
        from django.utils import timezone
        from dateutil.relativedelta import relativedelta
        
        end_date = timezone.now().date()
        start_date = end_date - relativedelta(months=months)
        
        recent_contributions = self.contributions.filter(
            date__gte=start_date,
            date__lte=end_date
        )
        
        if not recent_contributions.exists():
            return 0
        
        total_recent = recent_contributions.aggregate(models.Sum('amount'))['amount__sum'] or 0
        return float(total_recent) / months
    
    def estimate_months_to_target(self):
        """Estimate months remaining to reach target based on average savings."""
        avg = self.avg_monthly_savings(months=3)
        if avg <= 0:
            return None
        remaining = float(self.remaining_amount)
        return math.ceil(remaining / avg)
    
    def required_monthly_saving(self):
        """Calculate required monthly saving to reach target date."""
        if not self.target_date:
            return None
            
        from django.utils import timezone
        from dateutil.relativedelta import relativedelta
        
        today = timezone.now().date()
        if self.target_date <= today:
            return float(self.remaining_amount)
            
        months_remaining = relativedelta(self.target_date, today).months + (12 * relativedelta(self.target_date, today).years)
        if months_remaining <= 0:
            return float(self.remaining_amount)
            
        return float(self.remaining_amount) / months_remaining
