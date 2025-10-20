from django.db import models
from django.utils import timezone

class Contribution(models.Model):
    """Model representing a contribution towards a savings goal."""
    goal = models.ForeignKey('goals.Goal', on_delete=models.CASCADE, related_name='contributions')
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    date = models.DateField(default=timezone.now)
    note = models.TextField(blank=True)
    
    def __str__(self):
        return f"{self.goal.currency} {self.amount} on {self.date}"
    
    class Meta:
        ordering = ['-date']
        indexes = [
            models.Index(fields=['-date']),
            models.Index(fields=['goal', '-date']),
        ]
