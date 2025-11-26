# Quick Start Guide

## 5-Minute Setup

### Option 1: Using Python Virtual Environment (Recommended)

#### Windows:
```powershell
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start Django server
python manage.py runserver

# In another terminal, open frontend
cd ..\frontend
# Open index.html in your browser
```

#### macOS/Linux:
```bash
# Navigate to backend
cd backend

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start Django server
python manage.py runserver

# In another terminal, open frontend
cd ../frontend
# Open index.html in your browser
```

### Option 2: Without Virtual Environment

```bash
cd backend
pip install -r requirements.txt
python manage.py runserver
```

Then open `frontend/index.html` in your browser.

## What's Included

- ✅ **Backend**: Django REST API with task analysis endpoints
- ✅ **Frontend**: Beautiful, responsive web interface
- ✅ **Algorithm**: 4 different prioritization strategies
- ✅ **Tests**: 30+ unit test cases
- ✅ **Documentation**: Comprehensive README.md

## Key Files

| File | Purpose |
|------|---------|
| `backend/tasks/scoring.py` | Core priority algorithm (⭐ Main logic) |
| `backend/tasks/views.py` | API endpoints |
| `backend/tasks/tests.py` | Unit tests |
| `frontend/index.html` | Main interface |
| `frontend/script.js` | Frontend logic |
| `frontend/styles.css` | Styling |

## Testing the Algorithm

### Using the Frontend
1. Open `frontend/index.html`
2. Add some tasks using the form
3. Select a strategy from the dropdown
4. Click "Analyze & Prioritize"
5. View the sorted results!

### Using the API Directly
```bash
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

## Running Tests

```bash
cd backend
python manage.py test tasks.tests
```

You should see output like:
```
Ran 30 tests in X.XXXs
OK
```

## Troubleshooting

### "Module not found" errors
Make sure you've installed requirements:
```bash
pip install -r requirements.txt
```

### API not responding
Make sure Django server is running:
```bash
python manage.py runserver
```

### CORS errors
The backend is configured to allow all origins in development. If you see CORS errors:
1. Check that the API is running on `http://localhost:8000`
2. Try accessing from `http://127.0.0.1:8000` instead

### Port already in use
Change the port:
```bash
python manage.py runserver 8001
```
Then update the API_BASE_URL in `frontend/script.js` to `http://localhost:8001/api`

## Next Steps

1. **Read the README.md** for detailed algorithm explanation
2. **Check the inline code comments** in `scoring.py` for implementation details
3. **Review the test cases** in `tests.py` to understand edge cases
4. **Explore the UI** - try different strategies on the same tasks to see how results change

## Features to Try

- ✨ **Bulk Import**: Paste JSON array of tasks
- 🎯 **Smart Balance**: Default strategy, recommended for most users
- ⚡ **Fastest Wins**: Prioritize quick, easy tasks
- ⭐ **High Impact**: Prioritize important work only
- 📅 **Deadline Driven**: Prioritize by urgency
- 💡 **Get Suggestions**: See top 3 tasks for today
- 🔍 **Score Breakdown**: Toggle to see component details

Happy prioritizing! 🚀
