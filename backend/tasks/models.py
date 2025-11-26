"""
Task models.
"""
from django.db import models


class Task(models.Model):
    """Task model for persistence (optional for this MVP)."""
    
    IMPORTANCE_CHOICES = [(i, str(i)) for i in range(1, 11)]
    
    title = models.CharField(max_length=255)
    due_date = models.DateField()
    estimated_hours = models.FloatField()
    importance = models.IntegerField(choices=IMPORTANCE_CHOICES)
    dependencies = models.JSONField(default=list, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
