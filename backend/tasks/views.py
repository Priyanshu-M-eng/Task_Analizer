"""
API views for task analysis.
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from datetime import datetime

from .scoring import TaskPriorityScorer


@api_view(['POST'])
def analyze_tasks(request):
    """
    Analyze and prioritize a list of tasks.
    
    Expected request body:
    {
        "tasks": [
            {
                "id": "task1",
                "title": "Fix login bug",
                "due_date": "2025-11-30",
                "estimated_hours": 3,
                "importance": 8,
                "dependencies": []
            },
            ...
        ],
        "strategy": "smart_balance"  # optional
    }
    
    Returns: List of tasks sorted by priority score with explanations.
    """
    try:
        tasks = request.data.get('tasks', [])
        strategy = request.data.get('strategy', 'smart_balance')
        
        if not tasks:
            return Response(
                {'error': 'No tasks provided'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Add default ID if missing
        for i, task in enumerate(tasks):
            if 'id' not in task:
                task['id'] = f'task_{i}'
        
        # Score the tasks
        scorer = TaskPriorityScorer(strategy=strategy)
        scored_tasks = scorer.score_tasks(tasks)
        
        return Response({
            'strategy': strategy,
            'tasks': scored_tasks,
            'count': len(scored_tasks),
        }, status=status.HTTP_200_OK)
    
    except ValueError as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {'error': f'An error occurred: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
def suggest_tasks(request):
    """
    Get top 3 tasks to work on today.
    
    Expected request body:
    {
        "tasks": [...],
        "strategy": "smart_balance"  # optional
    }
    
    Returns: Top 3 tasks with detailed reasoning.
    """
    try:
        tasks = request.data.get('tasks', [])
        strategy = request.data.get('strategy', 'smart_balance')
        
        if not tasks:
            return Response(
                {'error': 'No tasks provided'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Add default ID if missing
        for i, task in enumerate(tasks):
            if 'id' not in task:
                task['id'] = f'task_{i}'
        
        # Get suggestions
        scorer = TaskPriorityScorer(strategy=strategy)
        suggestions = scorer.get_top_suggestions(tasks, limit=3)
        
        return Response({
            'strategy': strategy,
            'suggestions': suggestions,
            'count': len(suggestions),
        }, status=status.HTTP_200_OK)
    
    except ValueError as e:
        return Response(
            {'error': str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {'error': f'An error occurred: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def api_health(request):
    """Health check endpoint."""
    return Response({
        'status': 'healthy',
        'strategies': list(TaskPriorityScorer.STRATEGIES.keys()),
    })
