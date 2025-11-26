"""
Task priority scoring algorithm.

This module implements a flexible priority scoring system that considers:
1. Urgency: Based on due date (days remaining)
2. Importance: User-provided 1-10 rating
3. Effort: Estimated hours to complete (lower is better)
4. Dependencies: Number of blocking tasks
5. Blocking Impact: How many other tasks this task blocks

The algorithm uses weighted scoring with configurable weights to allow
different prioritization strategies.
"""

from datetime import datetime, timedelta
from typing import List, Dict, Tuple, Optional, Set
import math


class TaskPriorityScorer:
    """
    Calculates priority scores for tasks using a multi-factor algorithm.
    
    Supports multiple scoring strategies:
    - SMART_BALANCE: Balanced approach (default)
    - FASTEST_WINS: Prioritize low-effort tasks
    - HIGH_IMPACT: Prioritize importance
    - DEADLINE_DRIVEN: Prioritize by due date
    """
    
    # Scoring strategies with their weights
    STRATEGIES = {
        'smart_balance': {
            'urgency': 0.35,
            'importance': 0.30,
            'effort': 0.20,
            'dependencies': 0.15,
        },
        'fastest_wins': {
            'urgency': 0.20,
            'importance': 0.20,
            'effort': 0.50,
            'dependencies': 0.10,
        },
        'high_impact': {
            'urgency': 0.20,
            'importance': 0.50,
            'effort': 0.10,
            'dependencies': 0.20,
        },
        'deadline_driven': {
            'urgency': 0.60,
            'importance': 0.20,
            'effort': 0.10,
            'dependencies': 0.10,
        },
    }
    
    def __init__(self, strategy: str = 'smart_balance', reference_date: Optional[datetime] = None):
        """
        Initialize scorer with specified strategy.
        
        Args:
            strategy: One of 'smart_balance', 'fastest_wins', 'high_impact', 'deadline_driven'
            reference_date: Date to use for calculating urgency (defaults to today)
        """
        if strategy not in self.STRATEGIES:
            raise ValueError(f"Invalid strategy. Must be one of {list(self.STRATEGIES.keys())}")
        
        self.strategy = strategy
        self.weights = self.STRATEGIES[strategy]
        self.reference_date = reference_date or datetime.now().date()
    
    def score_tasks(self, tasks: List[Dict]) -> List[Dict]:
        """
        Score and sort a list of tasks.
        
        Args:
            tasks: List of task dictionaries
            
        Returns:
            List of tasks with added 'priority_score' and 'reason' fields, sorted by score
        """
        # Validate tasks and detect circular dependencies
        self._validate_tasks(tasks)
        task_id_map = {t['id']: t for t in tasks}
        circular_deps = self._detect_circular_dependencies(tasks)
        
        # Calculate scores for each task
        scored_tasks = []
        for task in tasks:
            task_copy = task.copy()
            
            # Calculate component scores
            urgency_score = self._calculate_urgency_score(task)
            importance_score = self._calculate_importance_score(task)
            effort_score = self._calculate_effort_score(task)
            dependency_score = self._calculate_dependency_score(task, task_id_map)
            
            # Calculate weighted total
            total_score = (
                urgency_score * self.weights['urgency'] +
                importance_score * self.weights['importance'] +
                effort_score * self.weights['effort'] +
                dependency_score * self.weights['dependencies']
            )
            
            # Add metadata
            task_copy['priority_score'] = round(total_score, 2)
            task_copy['score_breakdown'] = {
                'urgency': round(urgency_score, 2),
                'importance': round(importance_score, 2),
                'effort': round(effort_score, 2),
                'dependency': round(dependency_score, 2),
            }
            task_copy['circular_dependency'] = task['id'] in circular_deps
            
            scored_tasks.append(task_copy)
        
        # Sort by priority score (descending)
        scored_tasks.sort(key=lambda x: x['priority_score'], reverse=True)
        
        # Add reasoning
        for i, task in enumerate(scored_tasks, 1):
            task['reason'] = self._generate_reason(task, i)
        
        return scored_tasks
    
    def _validate_tasks(self, tasks: List[Dict]) -> None:
        """Validate task data and raise errors for invalid inputs."""
        if not isinstance(tasks, list):
            raise ValueError("Tasks must be a list")
        
        required_fields = {'id', 'title', 'due_date', 'estimated_hours', 'importance'}
        
        for i, task in enumerate(tasks):
            if not isinstance(task, dict):
                raise ValueError(f"Task {i} is not a dictionary")
            
            missing = required_fields - set(task.keys())
            if missing:
                raise ValueError(f"Task {i} missing fields: {missing}")
            
            # Validate importance is 1-10
            try:
                importance = int(task['importance'])
                if not 1 <= importance <= 10:
                    raise ValueError(f"Task {i}: importance must be between 1 and 10")
            except (ValueError, TypeError):
                raise ValueError(f"Task {i}: importance must be an integer")
            
            # Validate estimated_hours is positive
            try:
                hours = float(task['estimated_hours'])
                if hours <= 0:
                    raise ValueError(f"Task {i}: estimated_hours must be positive")
            except (ValueError, TypeError):
                raise ValueError(f"Task {i}: estimated_hours must be a number")
            
            # Validate due_date format
            try:
                self._parse_date(task['due_date'])
            except (ValueError, TypeError):
                raise ValueError(f"Task {i}: invalid due_date format (use YYYY-MM-DD)")
    
    def _parse_date(self, date_str: str) -> 'datetime.date':
        """Parse date string in YYYY-MM-DD format."""
        try:
            return datetime.strptime(date_str, '%Y-%m-%d').date()
        except ValueError:
            raise ValueError(f"Invalid date format: {date_str}. Use YYYY-MM-DD")
    
    def _calculate_urgency_score(self, task: Dict) -> float:
        """
        Calculate urgency score based on due date.
        
        Returns 0-100 score where:
        - Past due: 100
        - Due today: 90
        - Due in 1 day: 80
        - Gradually decreases as due date is further away
        """
        try:
            due_date = self._parse_date(task['due_date'])
        except (ValueError, TypeError):
            # If date is invalid, return medium urgency
            return 50
        
        days_until_due = (due_date - self.reference_date).days
        
        if days_until_due < 0:
            # Past due - maximum urgency, scaled by how overdue
            return min(100 + abs(days_until_due) * 5, 150)  # Cap at 150
        elif days_until_due == 0:
            return 90  # Due today
        elif days_until_due == 1:
            return 80  # Due tomorrow
        else:
            # Exponential decay: further away = lower urgency
            # Formula: 60 * e^(-days/10)
            return 60 * math.exp(-days_until_due / 10)
    
    def _calculate_importance_score(self, task: Dict) -> float:
        """
        Calculate importance score from user-provided rating.
        
        Converts 1-10 scale to 0-100 scale with emphasis on higher values.
        """
        try:
            importance = int(task['importance'])
            # Square the normalized value to emphasize higher importance
            return (importance / 10) ** 1.5 * 100
        except (ValueError, TypeError):
            return 50  # Default to medium importance
    
    def _calculate_effort_score(self, task: Dict) -> float:
        """
        Calculate effort score (lower effort = higher score).
        
        Uses inverse of estimated hours with a baseline.
        Quick tasks (<2 hours) get bonus points.
        """
        try:
            hours = float(task['estimated_hours'])
            
            if hours < 0.5:
                # Micro-tasks get max score + bonus
                return 100
            elif hours <= 2:
                # Quick wins: 1 - (hours / 2) gives 50-100 range
                return (1 - (hours - 0.5) / 2) * 100
            else:
                # Longer tasks: inverse with logarithmic scaling
                # Formula: 100 / (1 + log(hours))
                return max(0, 60 / (1 + math.log(hours)))
        except (ValueError, TypeError):
            return 50  # Default to medium effort
    
    def _calculate_dependency_score(self, task: Dict, task_id_map: Dict) -> float:
        """
        Calculate dependency score based on:
        1. Number of tasks this task blocks (blocking_impact)
        2. How many tasks block this task (blocked_by)
        
        Tasks that unblock others are prioritized.
        """
        blocking_count = 0
        blocked_by_count = 0
        
        # Count how many other tasks depend on this one
        task_id = task['id']
        for other_task in task_id_map.values():
            if other_task['id'] == task_id:
                continue
            deps = other_task.get('dependencies', [])
            if task_id in deps:
                blocking_count += 1
        
        # Count how many tasks this task depends on
        blocked_by_count = len(task.get('dependencies', []))
        
        # Score: higher if unblocks others, lower if blocked by others
        # Blocking others = +20 per task, blocked by others = -15 per task
        score = 50 + (blocking_count * 20) - (blocked_by_count * 15)
        
        return max(0, min(100, score))  # Clamp between 0-100
    
    def _detect_circular_dependencies(self, tasks: List[Dict]) -> Set[str]:
        """
        Detect circular dependencies in tasks.
        
        Returns set of task IDs that are part of a circular dependency.
        """
        task_id_map = {t['id']: t for t in tasks}
        circular = set()
        
        def has_cycle(task_id: str, visited: Set[str], rec_stack: Set[str]) -> bool:
            """Check if there's a cycle starting from task_id."""
            visited.add(task_id)
            rec_stack.add(task_id)
            
            task = task_id_map.get(task_id)
            if not task:
                return False
            
            for dep_id in task.get('dependencies', []):
                if dep_id not in visited:
                    if has_cycle(dep_id, visited, rec_stack):
                        return True
                elif dep_id in rec_stack:
                    circular.add(task_id)
                    circular.add(dep_id)
                    return True
            
            rec_stack.remove(task_id)
            return False
        
        visited = set()
        for task in tasks:
            if task['id'] not in visited:
                has_cycle(task['id'], visited, set())
        
        return circular
    
    def _generate_reason(self, task: Dict, rank: int) -> str:
        """Generate a human-readable explanation for the priority score."""
        breakdown = task['score_breakdown']
        highest_factor = max(breakdown.items(), key=lambda x: x[1])
        
        if task['circular_dependency']:
            return f"#{rank} (Circular dependency detected - review this task)"
        
        if highest_factor[0] == 'urgency':
            days_remaining = (self._parse_date(task['due_date']) - self.reference_date).days
            if days_remaining < 0:
                return f"#{rank} (OVERDUE by {abs(days_remaining)} days!)"
            else:
                return f"#{rank} (Due in {days_remaining} days)"
        elif highest_factor[0] == 'importance':
            return f"#{rank} (High importance - priority: {task['importance']}/10)"
        elif highest_factor[0] == 'effort':
            return f"#{rank} (Quick win - only {task['estimated_hours']} hours)"
        elif highest_factor[0] == 'dependency':
            deps = task.get('dependencies', [])
            if len(deps) == 0:
                return f"#{rank} (Unblocks other tasks)"
            else:
                return f"#{rank} (Blocked by {len(deps)} task(s))"
        
        return f"#{rank} (Balanced priority)"
    
    def get_top_suggestions(self, tasks: List[Dict], limit: int = 3) -> List[Dict]:
        """
        Get top N tasks for today with detailed reasoning.
        
        Args:
            tasks: List of task dictionaries
            limit: Number of top tasks to return (default 3)
            
        Returns:
            List of top tasks with detailed explanations
        """
        scored = self.score_tasks(tasks)
        suggestions = scored[:limit]
        
        for i, task in enumerate(suggestions, 1):
            task['suggestion_reason'] = self._generate_suggestion_reason(task, i)
        
        return suggestions
    
    def _generate_suggestion_reason(self, task: Dict, position: int) -> str:
        """Generate detailed reasoning for why a task is suggested."""
        breakdown = task['score_breakdown']
        importance = int(task['importance'])
        hours = float(task['estimated_hours'])
        
        reasons = []
        
        if breakdown['urgency'] > 70:
            days = (self._parse_date(task['due_date']) - self.reference_date).days
            if days < 0:
                reasons.append(f"⚠️  {abs(days)} days overdue")
            else:
                reasons.append(f"📅 Due in {days} days")
        
        if importance >= 8:
            reasons.append(f"⭐ High importance ({importance}/10)")
        
        if hours <= 2:
            reasons.append(f"⚡ Quick win ({hours}h)")
        
        if breakdown['dependency'] > 60:
            reasons.append("🔗 Unblocks other tasks")
        
        reason_text = " • ".join(reasons) if reasons else "Good candidate for today"
        return f"Position {position}: {reason_text}"
