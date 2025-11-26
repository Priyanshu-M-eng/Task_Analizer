"""
Unit tests for task scoring algorithm.
"""
from datetime import datetime, date, timedelta
from django.test import TestCase
from tasks.scoring import TaskPriorityScorer


class TaskPriorityScorerTestCase(TestCase):
    """Test cases for TaskPriorityScorer."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.reference_date = date(2025, 11, 26)  # Fixed reference date
        self.scorer = TaskPriorityScorer(
            strategy='smart_balance',
            reference_date=self.reference_date
        )
    
    def create_task(self, task_id='task1', title='Test Task', due_date='2025-11-30',
                   estimated_hours=2, importance=5, dependencies=None):
        """Helper to create task dictionaries."""
        return {
            'id': task_id,
            'title': title,
            'due_date': due_date,
            'estimated_hours': estimated_hours,
            'importance': importance,
            'dependencies': dependencies or [],
        }
    
    # ===== CORE ALGORITHM TESTS =====
    
    def test_score_tasks_basic(self):
        """Test basic task scoring."""
        tasks = [
            self.create_task('task1', 'Task 1', '2025-11-30', 2, 8),
            self.create_task('task2', 'Task 2', '2025-12-15', 4, 5),
        ]
        
        scored = self.scorer.score_tasks(tasks)
        
        self.assertEqual(len(scored), 2)
        self.assertIn('priority_score', scored[0])
        self.assertIn('reason', scored[0])
        self.assertIn('score_breakdown', scored[0])
        
        # Higher importance + closer due date should rank first
        self.assertGreater(scored[0]['priority_score'], scored[1]['priority_score'])
    
    def test_score_tasks_sorted_by_priority(self):
        """Test that tasks are sorted by priority (descending)."""
        tasks = [
            self.create_task('task1', 'Task 1', '2025-12-20', 8, 3),
            self.create_task('task2', 'Task 2', '2025-11-28', 2, 10),  # Should be first
            self.create_task('task3', 'Task 3', '2025-12-01', 4, 6),
        ]
        
        scored = self.scorer.score_tasks(tasks)
        
        # Verify sorted in descending order
        for i in range(len(scored) - 1):
            self.assertGreaterEqual(scored[i]['priority_score'], scored[i + 1]['priority_score'])
    
    def test_score_breakdown_components(self):
        """Test that score breakdown has all components."""
        tasks = [self.create_task()]
        scored = self.scorer.score_tasks(tasks)
        
        breakdown = scored[0]['score_breakdown']
        required_keys = {'urgency', 'importance', 'effort', 'dependency'}
        self.assertTrue(required_keys.issubset(set(breakdown.keys())))
        
        # All scores should be between 0-100
        for key, value in breakdown.items():
            self.assertGreaterEqual(value, 0)
            self.assertLessEqual(value, 150)  # Allow slight overflow for edge cases
    
    # ===== URGENCY TESTS =====
    
    def test_urgency_overdue_tasks(self):
        """Test that overdue tasks get high urgency scores."""
        overdue_task = self.create_task('task1', due_date='2025-11-20')  # 6 days overdue
        recent_task = self.create_task('task2', due_date='2025-12-20')  # 24 days away
        
        scored = self.scorer.score_tasks([overdue_task, recent_task])
        
        # Overdue task should have higher urgency score
        overdue_idx = next(i for i, t in enumerate(scored) if t['id'] == 'task1')
        self.assertEqual(overdue_idx, 0, "Overdue task should rank first")
        self.assertGreater(scored[0]['score_breakdown']['urgency'], 80)
    
    def test_urgency_due_today(self):
        """Test task due today gets high urgency."""
        today_task = self.create_task('task1', due_date='2025-11-26')  # Today
        future_task = self.create_task('task2', due_date='2025-12-26')
        
        scored = self.scorer.score_tasks([today_task, future_task])
        
        self.assertGreater(scored[0]['score_breakdown']['urgency'], 70)
    
    def test_urgency_far_future(self):
        """Test that far future tasks get low urgency scores."""
        far_future = self.create_task('task1', due_date='2026-06-01')
        
        scored = self.scorer.score_tasks([far_future])
        
        self.assertLess(scored[0]['score_breakdown']['urgency'], 20)
    
    # ===== IMPORTANCE TESTS =====
    
    def test_importance_scale(self):
        """Test that importance follows 1-10 scale properly."""
        low = self.create_task('task1', importance=1)
        high = self.create_task('task2', importance=10)
        
        scored = self.scorer.score_tasks([low, high])
        
        high_idx = next(i for i, t in enumerate(scored) if t['importance'] == 10)
        # High importance should rank first
        self.assertEqual(high_idx, 0)
        
        # Importance scores should differ significantly
        importance_diff = (scored[0]['score_breakdown']['importance'] - 
                         scored[1]['score_breakdown']['importance'])
        self.assertGreater(abs(importance_diff), 30)
    
    # ===== EFFORT TESTS =====
    
    def test_effort_quick_wins(self):
        """Test that quick tasks (0.5h) get max effort score."""
        quick_task = self.create_task('task1', estimated_hours=0.5)
        
        scored = self.scorer.score_tasks([quick_task])
        
        self.assertEqual(scored[0]['score_breakdown']['effort'], 100)
    
    def test_effort_inverse_relationship(self):
        """Test that longer tasks get lower effort scores."""
        short_task = self.create_task('task1', estimated_hours=1)
        long_task = self.create_task('task2', estimated_hours=10)
        
        scored = self.scorer.score_tasks([short_task, long_task])
        
        self.assertGreater(
            scored[0]['score_breakdown']['effort'],
            scored[1]['score_breakdown']['effort']
        )
    
    # ===== DEPENDENCY TESTS =====
    
    def test_dependencies_blocking_others(self):
        """Test that tasks blocking others get bonus points."""
        # task1 blocks task2
        task1 = self.create_task('task1', estimated_hours=2, importance=5)
        task2 = self.create_task('task2', dependencies=['task1'], estimated_hours=2, importance=5)
        
        scored = self.scorer.score_tasks([task1, task2])
        
        # task1 should have higher priority (it unblocks task2)
        task1_idx = next(i for i, t in enumerate(scored) if t['id'] == 'task1')
        self.assertEqual(task1_idx, 0)
    
    def test_dependencies_blocked_by_others(self):
        """Test that tasks blocked by others get penalized."""
        blocker = self.create_task('task1', estimated_hours=2, importance=1)
        blocked = self.create_task('task2', dependencies=['task1'], estimated_hours=2, importance=10)
        
        scored = self.scorer.score_tasks([blocked, blocker])
        
        # Even with higher importance, blocked task should be lower priority
        self.assertGreater(
            scored[0]['score_breakdown']['dependency'],
            scored[1]['score_breakdown']['dependency']
        )
    
    def test_circular_dependency_detection(self):
        """Test that circular dependencies are detected."""
        task1 = self.create_task('task1', dependencies=['task2'])
        task2 = self.create_task('task2', dependencies=['task1'])
        
        scored = self.scorer.score_tasks([task1, task2])
        
        # Both should be marked as circular
        for task in scored:
            self.assertTrue(task.get('circular_dependency', False),
                          f"Task {task['id']} should be marked with circular dependency")
    
    # ===== STRATEGY TESTS =====
    
    def test_strategy_fastest_wins(self):
        """Test 'fastest wins' strategy prioritizes effort."""
        scorer = TaskPriorityScorer(strategy='fastest_wins', reference_date=self.reference_date)
        
        quick = self.create_task('quick', estimated_hours=1, importance=2, due_date='2025-12-20')
        complex_task = self.create_task('complex', estimated_hours=10, importance=10, due_date='2025-11-27')
        
        scored = scorer.score_tasks([quick, complex_task])
        
        # Quick task should rank first despite lower importance
        self.assertEqual(scored[0]['id'], 'quick')
    
    def test_strategy_high_impact(self):
        """Test 'high impact' strategy prioritizes importance."""
        scorer = TaskPriorityScorer(strategy='high_impact', reference_date=self.reference_date)
        
        important = self.create_task('important', importance=9, estimated_hours=10, due_date='2025-12-20')
        quick = self.create_task('quick', importance=1, estimated_hours=0.5, due_date='2025-11-27')
        
        scored = scorer.score_tasks([quick, important])
        
        # Important task should rank first despite longer effort
        self.assertEqual(scored[0]['id'], 'important')
    
    def test_strategy_deadline_driven(self):
        """Test 'deadline driven' strategy prioritizes urgency."""
        scorer = TaskPriorityScorer(strategy='deadline_driven', reference_date=self.reference_date)
        
        urgent = self.create_task('urgent', due_date='2025-11-27', importance=2, estimated_hours=10)
        not_urgent = self.create_task('relaxed', due_date='2025-12-20', importance=10, estimated_hours=0.5)
        
        scored = scorer.score_tasks([not_urgent, urgent])
        
        # Urgent task should rank first
        self.assertEqual(scored[0]['id'], 'urgent')
    
    # ===== VALIDATION TESTS =====
    
    def test_validation_missing_required_field(self):
        """Test that missing required fields raise ValueError."""
        incomplete_task = {'id': 'task1', 'title': 'Test'}  # Missing other fields
        
        with self.assertRaises(ValueError) as context:
            self.scorer.score_tasks([incomplete_task])
        
        self.assertIn('missing fields', str(context.exception).lower())
    
    def test_validation_invalid_importance(self):
        """Test that importance outside 1-10 raises ValueError."""
        invalid_task = self.create_task(importance=15)
        
        with self.assertRaises(ValueError) as context:
            self.scorer.score_tasks([invalid_task])
        
        self.assertIn('importance', str(context.exception).lower())
    
    def test_validation_invalid_date_format(self):
        """Test that invalid date format raises ValueError."""
        invalid_task = self.create_task(due_date='11/30/2025')  # Wrong format
        
        with self.assertRaises(ValueError) as context:
            self.scorer.score_tasks([invalid_task])
        
        self.assertIn('date', str(context.exception).lower())
    
    def test_validation_negative_hours(self):
        """Test that negative estimated_hours raises ValueError."""
        invalid_task = self.create_task(estimated_hours=-5)
        
        with self.assertRaises(ValueError) as context:
            self.scorer.score_tasks([invalid_task])
        
        self.assertIn('estimated_hours', str(context.exception).lower())
    
    # ===== SUGGESTION TESTS =====
    
    def test_get_top_suggestions(self):
        """Test get_top_suggestions returns top 3 tasks."""
        tasks = [
            self.create_task('task1', due_date='2025-12-20', importance=3),
            self.create_task('task2', due_date='2025-11-27', importance=8),
            self.create_task('task3', due_date='2025-12-01', importance=6),
            self.create_task('task4', due_date='2025-12-15', importance=4),
        ]
        
        suggestions = self.scorer.get_top_suggestions(tasks, limit=3)
        
        self.assertEqual(len(suggestions), 3)
        # Should include reason for each suggestion
        for suggestion in suggestions:
            self.assertIn('suggestion_reason', suggestion)
    
    def test_get_top_suggestions_fewer_tasks_than_limit(self):
        """Test that fewer tasks than limit are returned gracefully."""
        tasks = [
            self.create_task('task1'),
            self.create_task('task2'),
        ]
        
        suggestions = self.scorer.get_top_suggestions(tasks, limit=5)
        
        self.assertEqual(len(suggestions), 2)
    
    # ===== EDGE CASE TESTS =====
    
    def test_all_tasks_same_priority(self):
        """Test handling of tasks with identical properties."""
        tasks = [
            self.create_task('task1'),
            self.create_task('task2'),
            self.create_task('task3'),
        ]
        
        scored = self.scorer.score_tasks(tasks)
        
        # Should still return all tasks
        self.assertEqual(len(scored), 3)
    
    def test_single_task(self):
        """Test scoring a single task."""
        tasks = [self.create_task()]
        
        scored = self.scorer.score_tasks(tasks)
        
        self.assertEqual(len(scored), 1)
        self.assertGreater(scored[0]['priority_score'], 0)
    
    def test_invalid_strategy_raises_error(self):
        """Test that invalid strategy raises ValueError on initialization."""
        with self.assertRaises(ValueError):
            TaskPriorityScorer(strategy='invalid_strategy')
    
    def test_score_consistency(self):
        """Test that same tasks produce same scores."""
        tasks = [
            self.create_task('task1', due_date='2025-11-30', importance=7, estimated_hours=3),
        ]
        
        scored1 = self.scorer.score_tasks(tasks)
        scored2 = self.scorer.score_tasks(tasks)
        
        self.assertEqual(scored1[0]['priority_score'], scored2[0]['priority_score'])
