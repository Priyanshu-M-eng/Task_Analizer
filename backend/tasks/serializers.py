"""
Serializers for task API.
"""
from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    """Serializer for Task model."""
    
    class Meta:
        model = Task
        fields = ['id', 'title', 'due_date', 'estimated_hours', 'importance', 'dependencies']


class TaskAnalysisSerializer(serializers.Serializer):
    """Serializer for task analysis endpoint."""
    
    tasks = serializers.ListField(
        child=serializers.DictField(),
        help_text="List of tasks to analyze"
    )
    strategy = serializers.ChoiceField(
        choices=['smart_balance', 'fastest_wins', 'high_impact', 'deadline_driven'],
        default='smart_balance',
        help_text="Scoring strategy to use"
    )
