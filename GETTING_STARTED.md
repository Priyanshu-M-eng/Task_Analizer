# 🚀 Getting Started with Task Priority Analyzer

## What You Have

A complete, production-ready task prioritization application with:

- ✅ **Backend**: Django REST API with intelligent priority algorithm
- ✅ **Frontend**: Beautiful, responsive web interface
- ✅ **Tests**: 30+ comprehensive unit tests
- ✅ **Documentation**: 5 detailed guides

## 🎯 5-Minute Quick Start

### Windows PowerShell

```powershell
# 1. Navigate to backend
cd backend

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start Django server
python manage.py runserver

# 5. In another PowerShell window, go to frontend
cd frontend
# Open index.html in your browser
```

### macOS/Linux

```bash
# 1. Navigate to backend
cd backend

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start Django server
python manage.py runserver

# 5. In another terminal, go to frontend
cd frontend
# Open index.html in your browser
```

## 🧪 Verify Everything Works

### Run Tests
```bash
cd backend
python manage.py test tasks.tests
```

**Expected Output**:
```
Ran 30 tests in X.XXXs
OK
```

### Test API Endpoint
```bash
curl -X POST http://localhost:8000/api/health/
```

**Expected Response**:
```json
{
  "status": "healthy",
  "strategies": ["smart_balance", "fastest_wins", "high_impact", "deadline_driven"]
}
```

## 📖 Documentation Map

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **COMPLETION_SUMMARY.md** | Overview and status | 5 min |
| **README.md** | Full algorithm explanation | 15 min |
| **QUICK_START.md** | Setup and troubleshooting | 5 min |
| **TESTING.md** | Test scenarios and debugging | 10 min |
| **FILE_MANIFEST.md** | Project structure details | 5 min |

## 🎮 Try It Out

### Adding Tasks

1. Open `frontend/index.html`
2. **Single Task Tab**:
   - Title: "Fix critical bug"
   - Due Date: Tomorrow
   - Hours: 3
   - Importance: 8/10
   - Click "Add Task"

3. **Add More Tasks** with different priorities

4. **Analyze & Prioritize**:
   - Select strategy: "🎯 Smart Balance"
   - Click "🔍 Analyze & Prioritize"
   - See results sorted by priority

### Testing Different Strategies

1. **Add test tasks** with:
   - One urgent (due tomorrow, low importance, quick)
   - One important (due next month, high importance, slow)

2. **Try each strategy**:
   - 🎯 Smart Balance → Balanced approach
   - ⚡ Fastest Wins → Prioritizes quick task
   - ⭐ High Impact → Prioritizes important task
   - 📅 Deadline Driven → Prioritizes urgent task

3. **Notice how order changes** based on strategy

## 💡 Key Features to Explore

### Algorithm Strategies
- **Smart Balance**: Recommended for most users (35% urgency, 30% importance, 20% effort, 15% dependencies)
- **Fastest Wins**: For momentum building (50% effort)
- **High Impact**: For important work (50% importance)
- **Deadline Driven**: For urgent situations (60% urgency)

### Advanced Features
- **Score Breakdown**: Toggle checkbox to see component details
- **Circular Dependencies**: Automatically detected and flagged ⚠️
- **Bulk Import**: Paste JSON array of tasks
- **Suggestions**: Get top 3 tasks for today with reasoning

### Data Handling
- **Past-due tasks**: Escalated urgency (score > 100)
- **Quick wins**: Tasks < 0.5h get maximum effort score
- **Dependencies**: Tasks blocking others get bonus points
- **Validation**: Detailed error messages for invalid input

## 📊 Algorithm Visualization

### Priority Score Components

```
FINAL SCORE = (Urgency × Weight) + (Importance × Weight) + (Effort × Weight) + (Dependency × Weight)

Smart Balance Strategy:
Task Due Tomorrow (Urgency: 80) × 35% = 28
Importance 8/10 (Score: 84) × 30% = 25.2
3 Hours (Effort: 67) × 20% = 13.4
No Dependencies × 15% = 0
─────────────────────────────────
TOTAL PRIORITY SCORE = 66.6 ✓
```

## 🔍 Understanding the Output

### Results Table Shows

| Column | Meaning |
|--------|---------|
| Rank | Position (1-10) |
| Title | Task name |
| Score | Priority score (0-100) |
| Breakdown | Component contribution (optionally shown) |
| Due Date | When it's due |
| Effort | Estimated hours |
| Importance | User rating (1-10) |
| Reason | Why it ranked here |

### Color Coding

- 🔴 **Red (High)**: Score 70+
- 🟠 **Orange (Medium)**: Score 40-70
- 🟢 **Green (Low)**: Score < 40

## 🛠️ Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### Module Not Found
```bash
pip install -r requirements.txt
```

### CORS Error
- Already configured for development
- Django running on localhost:8000
- Frontend running as HTML file or on localhost:8080

### Tests Failing
```bash
# Make sure Django is set up
python manage.py migrate

# Run tests with verbose output
python manage.py test tasks.tests -v 2
```

## 📚 Project Structure at a Glance

```
├── backend/
│   ├── manage.py ..................... Django CLI
│   ├── requirements.txt .............. Dependencies
│   ├── task_analyzer/ ................ Django project config
│   └── tasks/
│       ├── scoring.py ................ ⭐ MAIN ALGORITHM
│       ├── views.py .................. API endpoints
│       ├── tests.py .................. 30+ unit tests
│       └── ... (models, serializers, etc)
│
├── frontend/
│   ├── index.html .................... Web interface
│   ├── styles.css .................... Styling (responsive)
│   └── script.js ..................... Frontend logic
│
└── docs/
    ├── README.md ..................... Full documentation
    ├── QUICK_START.md ................ Setup guide
    ├── TESTING.md .................... Test guide
    └── ... (other guides)
```

## 🎓 What Each Component Does

### Backend
- **Django App**: Serves REST API with task analysis
- **Scoring Algorithm**: Multi-factor priority calculation
- **Validation**: Checks task data for validity
- **Tests**: 30+ cases for algorithm verification

### Frontend
- **Task Input**: Add single or bulk tasks
- **Strategy Selection**: Choose prioritization approach
- **Analysis Button**: Calls backend API
- **Results Display**: Shows sorted tasks with scores
- **Responsive Design**: Works on all screen sizes

## 🚀 Advanced Usage

### Using the API Directly

```bash
# Analyze tasks with smart_balance strategy
curl -X POST http://localhost:8000/api/tasks/analyze/ \
  -H "Content-Type: application/json" \
  -d '{
    "tasks": [
      {
        "id": "task1",
        "title": "Fix bug",
        "due_date": "2025-11-27",
        "estimated_hours": 2,
        "importance": 8,
        "dependencies": []
      }
    ],
    "strategy": "smart_balance"
  }'
```

### Testing with Python

```python
from tasks.scoring import TaskPriorityScorer

scorer = TaskPriorityScorer(strategy='smart_balance')
tasks = [...]
scored = scorer.score_tasks(tasks)
for task in scored:
    print(f"{task['title']}: {task['priority_score']}")
```

## 📈 Sample Data

Check `SAMPLE_TASKS.json` for 10 pre-built tasks you can bulk import to test:
- Tasks with varying due dates
- Different importance levels
- Various effort estimates
- Some with dependencies
- One overdue example

## ✅ Verification Checklist

Before considering setup complete:

- [ ] Django server starts without errors
- [ ] Frontend loads in browser
- [ ] Can add tasks through form
- [ ] Can bulk import JSON
- [ ] "Analyze" button returns results
- [ ] Different strategies show different rankings
- [ ] Score breakdown can toggle on/off
- [ ] Suggestions endpoint works
- [ ] Unit tests pass (30/30)
- [ ] No JavaScript console errors

## 🎯 Next Steps

1. **Explore the Code**
   - Read `scoring.py` to understand algorithm
   - Check `views.py` for API structure
   - Review `script.js` for frontend logic

2. **Run the Tests**
   - See algorithm in action
   - Understand edge cases
   - Verify everything works

3. **Try Different Scenarios**
   - Add conflicting tasks
   - Create dependency chains
   - Test with overdue items

4. **Customize It**
   - Modify strategy weights
   - Add new strategies
   - Extend with new features

## 📞 Need Help?

| Issue | Location |
|-------|----------|
| Setup errors | QUICK_START.md |
| How to test | TESTING.md |
| Algorithm details | README.md |
| File structure | FILE_MANIFEST.md |
| Code questions | Inline comments |

## 🎊 You're Ready!

Your Task Priority Analyzer is complete and ready to use. Start with the quick start above, then explore the documentation and code.

**Happy prioritizing!** 🚀

---

**Status**: ✅ Production Ready | **Files**: 23 | **Tests**: 30+ | **Documentation**: 6 guides
