# Testing the Task Priority Analyzer

## 🧪 How to Test the Application

### Method 1: Using the Web Interface (Recommended)

#### Step 1: Start the Backend
```bash
cd backend
# Activate virtual environment (if using one)
python manage.py runserver
```

You should see:
```
Starting development server at http://127.0.0.1:8000/
```

#### Step 2: Open the Frontend
```bash
cd frontend
# Open index.html in your browser
# Or use Python to serve it:
# python -m http.server 8080
```

Visit `http://localhost:8000/frontend/index.html` or open the HTML file directly.

#### Step 3: Add Tasks

**Option A: Single Task**
1. Click "Single Task" tab (default)
2. Fill in the form:
   - Title: "Fix critical bug"
   - Due Date: 2025-11-27 (tomorrow)
   - Estimated Hours: 3
   - Importance: 8
   - Dependencies: (leave empty)
3. Click "Add Task"
4. Repeat for more tasks

**Option B: Bulk Import**
1. Click "Bulk Import (JSON)" tab
2. Paste the JSON from `SAMPLE_TASKS.json`:
   ```json
   {
     "tasks": [
       {
         "id": "task1",
         "title": "Fix critical login bug",
         "due_date": "2025-11-27",
         "estimated_hours": 3,
         "importance": 9,
         "dependencies": []
       },
       ...
     ]
   }
   ```
3. Click "Import Tasks"

#### Step 4: Analyze Tasks

1. Select a strategy from the dropdown:
   - 🎯 Smart Balance (default)
   - ⚡ Fastest Wins
   - ⭐ High Impact
   - 📅 Deadline Driven

2. Click "🔍 Analyze & Prioritize"

3. Review the results:
   - Priority scores
   - Score breakdown (toggle checkbox)
   - Due dates and effort
   - Reasoning for each rank

#### Step 5: Get Suggestions

1. Click "💡 Get Today's Suggestions"
2. See top 3 tasks with detailed reasoning
3. Read "About the Selected Strategy" explanation

### Method 2: Unit Tests

#### Run All Tests
```bash
cd backend
python manage.py test tasks.tests
```

Expected output:
```
Ran 30 tests in X.XXXs
OK
```

#### Run Specific Test Category
```bash
# Only urgency tests
python manage.py test tasks.tests.TaskPriorityScorerTestCase.test_urgency_overdue_tasks

# Only strategy tests
python manage.py test tasks.tests.TaskPriorityScorerTestCase.test_strategy_fastest_wins
```

#### Test Categories

| Category | Test Count | What's Tested |
|----------|---|---|
| Core Algorithm | 5 | Basic scoring, sorting, breakdown |
| Urgency | 3 | Overdue, today, far future |
| Importance | 1 | 1-10 scale mapping |
| Effort | 2 | Quick wins, inverse relationship |
| Dependencies | 3 | Blocking others, blocked by, circular |
| Strategies | 3 | Fastest Wins, High Impact, Deadline |
| Validation | 4 | Missing fields, invalid importance, dates, hours |
| Suggestions | 2 | Top 3, fewer than limit |
| Edge Cases | 4 | Identical properties, single task, invalid strategy, consistency |

### Method 3: API Curl Commands

#### Test /api/tasks/analyze/

```bash
curl -X POST http://localhost:8000/api/tasks/analyze/ \
  -H "Content-Type: application/json" \
  -d '{
    "tasks": [
      {
        "id": "task1",
        "title": "Fix login bug",
        "due_date": "2025-11-27",
        "estimated_hours": 3,
        "importance": 8,
        "dependencies": []
      },
      {
        "id": "task2",
        "title": "Write docs",
        "due_date": "2025-12-15",
        "estimated_hours": 5,
        "importance": 4,
        "dependencies": ["task1"]
      }
    ],
    "strategy": "smart_balance"
  }'
```

Expected response:
```json
{
  "strategy": "smart_balance",
  "tasks": [
    {
      "id": "task1",
      "priority_score": 75.43,
      "reason": "#1 (Due in 1 day)",
      ...
    },
    {
      "id": "task2",
      "priority_score": 45.21,
      "reason": "#2 (Blocked by 1 task(s))",
      ...
    }
  ],
  "count": 2
}
```

#### Test /api/tasks/suggest/

```bash
curl -X POST http://localhost:8000/api/tasks/suggest/ \
  -H "Content-Type: application/json" \
  -d '{
    "tasks": [
      {
        "id": "task1",
        "title": "Fix critical bug",
        "due_date": "2025-11-27",
        "estimated_hours": 2,
        "importance": 9,
        "dependencies": []
      },
      {
        "id": "task2",
        "title": "Update docs",
        "due_date": "2025-12-20",
        "estimated_hours": 4,
        "importance": 3,
        "dependencies": []
      }
    ],
    "strategy": "smart_balance"
  }'
```

#### Test /api/health/

```bash
curl http://localhost:8000/api/health/
```

Expected response:
```json
{
  "status": "healthy",
  "strategies": ["smart_balance", "fastest_wins", "high_impact", "deadline_driven"]
}
```

## 📊 Test Scenarios

### Scenario 1: Simple Task Sorting
**Goal**: Verify basic sorting works

**Tasks**:
- Task A: Due 2025-11-27, Importance 8, 2h
- Task B: Due 2025-12-20, Importance 5, 1h

**Expected**: Task A ranks first (sooner deadline + higher importance)

### Scenario 2: Quick Wins Strategy
**Goal**: Verify "Fastest Wins" prioritizes low-effort tasks

**Tasks**:
- Quick: 0.5h, Importance 2, Due 2025-12-20
- Complex: 10h, Importance 10, Due 2025-11-27

**Select Strategy**: Fastest Wins

**Expected**: Quick task ranks first despite lower importance

### Scenario 3: Deadline Driven Strategy
**Goal**: Verify "Deadline Driven" prioritizes urgency

**Tasks**:
- Urgent: Due 2025-11-27, Importance 2, 5h
- Important: Due 2025-12-20, Importance 10, 2h

**Select Strategy**: Deadline Driven

**Expected**: Urgent task ranks first despite lower importance

### Scenario 4: Overdue Task Handling
**Goal**: Verify overdue tasks are escalated

**Tasks**:
- Overdue: Due 2025-11-20 (6 days ago), Importance 3, 2h
- Future: Due 2025-12-10, Importance 8, 2h

**Expected**: Overdue task ranks first (urgency score > 100)

### Scenario 5: Circular Dependencies
**Goal**: Verify circular dependencies are detected

**Tasks**:
- Task A: Dependencies: [Task B]
- Task B: Dependencies: [Task C]
- Task C: Dependencies: [Task A]

**Expected**: All three tasks marked with ⚠️ "Circular dependency" warning

### Scenario 6: Dependency Blocking
**Goal**: Verify blocking relationships affect priority

**Tasks**:
- Blocker: No dependencies, Importance 5, 2h
- Blocked: Dependencies: [Blocker], Importance 10, 2h

**Expected**: Blocker ranks higher (unblocks important work)

### Scenario 7: Bulk Import
**Goal**: Verify JSON bulk import works correctly

**Action**:
1. Click "Bulk Import (JSON)" tab
2. Paste SAMPLE_TASKS.json content
3. Click "Import Tasks"

**Expected**: 
- All 10 tasks imported successfully
- Task count shows "10"
- Success message appears

### Scenario 8: Error Handling

**Test Missing Field**:
```json
{
  "tasks": [
    {
      "id": "task1",
      "title": "Task"
      // Missing due_date, estimated_hours, importance
    }
  ]
}
```
**Expected**: Error message "Task 0 missing fields: ..."

**Test Invalid Importance**:
```json
{
  "tasks": [
    {
      "id": "task1",
      "title": "Task",
      "due_date": "2025-11-27",
      "estimated_hours": 2,
      "importance": 15  // > 10
    }
  ]
}
```
**Expected**: Error message "Task 0: importance must be between 1 and 10"

**Test Invalid Date**:
```json
{
  "tasks": [
    {
      "id": "task1",
      "title": "Task",
      "due_date": "11/27/2025",  // Wrong format
      "estimated_hours": 2,
      "importance": 5
    }
  ]
}
```
**Expected**: Error message about date format

### Scenario 9: Strategy Comparison
**Goal**: Show how different strategies rank the same tasks

**Action**:
1. Add tasks (multiple with varying properties)
2. Select "Smart Balance" → Analyze
3. Select "Fastest Wins" → Analyze
4. Select "High Impact" → Analyze
5. Select "Deadline Driven" → Analyze

**Expected**: Different orderings based on strategy weights

### Scenario 10: Score Breakdown Toggle
**Goal**: Verify score breakdown visibility toggle

**Action**:
1. Analyze some tasks
2. Check "Show Score Breakdown" checkbox
3. Observe breakdown appears in each row
4. Uncheck checkbox
5. Observe breakdown disappears

**Expected**: Smooth toggle of visibility, proper formatting

## 🔍 Debugging Tips

### Frontend Issues
- Check browser console (F12) for JavaScript errors
- Verify Django server is running on localhost:8000
- Check Network tab to see API request/response
- Try opening with http://127.0.0.1:8000 instead of localhost

### Backend Issues
- Check Django console output for error messages
- Verify all dependencies installed: `pip list`
- Test API directly with curl to isolate frontend
- Check Python version: `python --version`

### Common Issues & Solutions

**"Module not found" error**:
```bash
pip install -r requirements.txt
```

**CORS error**:
- Already handled in settings.py for development
- Check Django server is on port 8000

**Port 8000 already in use**:
```bash
python manage.py runserver 8001
# Then update script.js API_BASE_URL to localhost:8001
```

**Tests fail**:
```bash
# Make sure database is set up
python manage.py migrate

# Run with verbose output
python manage.py test tasks.tests -v 2
```

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Django server starts without errors
- [ ] Frontend loads in browser
- [ ] Can add individual task
- [ ] Can bulk import JSON
- [ ] Can analyze tasks
- [ ] Strategy dropdown works
- [ ] All 4 strategies produce different results
- [ ] Score breakdown toggles
- [ ] Get suggestions works
- [ ] Error messages appear on invalid input
- [ ] Unit tests pass (30/30)
- [ ] Circular dependencies detected
- [ ] Overdue tasks prioritized
- [ ] Quick tasks get high effort score

---

**Happy Testing! 🧪**

If you encounter any issues, refer to:
1. QUICK_START.md for setup help
2. README.md for detailed documentation
3. Inline code comments for implementation details
