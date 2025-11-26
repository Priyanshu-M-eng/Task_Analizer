# 📖 Task Priority Analyzer - Documentation Index

Welcome! This is your complete Task Priority Analyzer application. Here's what you need to know:

## 🚀 Quick Navigation

### Start Here (Pick One)
1. **Just want to run it?** → Read [GETTING_STARTED.md](GETTING_STARTED.md) (5 min)
2. **Want full details?** → Read [README.md](README.md) (15 min)
3. **Need to test?** → Read [TESTING.md](TESTING.md) (10 min)

## 📚 Documentation Files

### Essential Reading
| Document | Purpose | Time |
|----------|---------|------|
| **[GETTING_STARTED.md](GETTING_STARTED.md)** | Quick start guide | 5 min |
| **[README.md](README.md)** | Complete documentation | 15 min |
| **[QUICK_START.md](QUICK_START.md)** | Setup instructions | 5 min |

### Reference Materials
| Document | Purpose | Time |
|----------|---------|------|
| **[TESTING.md](TESTING.md)** | Test guide & scenarios | 10 min |
| **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** | Project overview | 5 min |
| **[FILE_MANIFEST.md](FILE_MANIFEST.md)** | File structure details | 5 min |
| **[COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md)** | Status & achievements | 5 min |

### Data Files
- **[SAMPLE_TASKS.json](SAMPLE_TASKS.json)** - 10 pre-built tasks for testing

## 📁 Project Structure

```
PriyanshuAssesment/
├── 📚 Documentation (7 files)
│   ├── README.md .................. Complete algorithm & setup guide
│   ├── GETTING_STARTED.md ......... Quick start guide ⭐ Start here!
│   ├── QUICK_START.md ............ 5-minute setup
│   ├── TESTING.md ................ Test scenarios & debugging
│   ├── PROJECT_SUMMARY.md ........ Project overview
│   ├── FILE_MANIFEST.md .......... File structure
│   └── COMPLETION_SUMMARY.md ..... Status & achievements
│
├── 📂 Backend (Django REST API)
│   └── backend/
│       ├── manage.py ............ Django CLI
│       ├── requirements.txt ..... Dependencies
│       ├── task_analyzer/ ....... Django config
│       └── tasks/
│           ├── scoring.py ....... ⭐ MAIN ALGORITHM (377 lines)
│           ├── views.py ......... API endpoints (80 lines)
│           ├── tests.py ......... Unit tests (450+ lines, 30+ cases)
│           ├── models.py ........ Data models
│           ├── serializers.py ... DRF serializers
│           └── urls.py .......... URL routing
│
├── 📂 Frontend (Web Interface)
│   └── frontend/
│       ├── index.html ........... Web interface (250+ lines)
│       ├── styles.css ........... Responsive styling (1000+ lines)
│       └── script.js ............ Frontend logic (500+ lines)
│
├── 📄 Data Files
│   ├── SAMPLE_TASKS.json ........ Test data
│   └── .gitignore .............. Git configuration
│
└── 📄 THIS FILE
    └── INDEX.md ................. You are here!
```

## 🎯 What This Project Does

A smart task prioritization system that analyzes tasks and ranks them by priority based on:
- **Urgency** (due date)
- **Importance** (1-10 rating)
- **Effort** (hours to complete)
- **Dependencies** (blocking relationships)

## ✨ Key Features

✅ Multi-factor priority algorithm
✅ 4 configurable strategies
✅ REST API for task analysis
✅ Beautiful responsive web UI
✅ Circular dependency detection
✅ 30+ comprehensive unit tests
✅ Complete documentation

## 🚀 5-Minute Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
python manage.py runserver

# Frontend
cd frontend
# Open index.html in browser
```

See [GETTING_STARTED.md](GETTING_STARTED.md) for detailed instructions.

## 🧪 Verify Everything Works

```bash
cd backend
python manage.py test tasks.tests
# Expected: Ran 30 tests in X.XXXs - OK
```

## 📊 Project Statistics

| Metric | Value |
|--------|-------|
| Total Files | 23 |
| Total Lines | 4,700+ |
| Test Cases | 30+ |
| API Endpoints | 3 |
| Strategies | 4 |
| Development Time | 5.5 hours |

## 🔑 Key Files Explained

### Core Algorithm (⭐ Main Logic)
- **`backend/tasks/scoring.py`** (377 lines)
  - TaskPriorityScorer class
  - 4 scoring strategies
  - Circular dependency detection
  - Comprehensive validation

### API Endpoints
- **`backend/tasks/views.py`** (80 lines)
  - `/api/tasks/analyze/` - Analyze tasks
  - `/api/tasks/suggest/` - Get top 3 suggestions
  - `/api/health/` - Health check

### Unit Tests
- **`backend/tasks/tests.py`** (450+ lines)
  - 30+ test cases
  - All algorithm factors tested
  - Edge cases covered

### Frontend
- **`frontend/index.html`** (250+ lines) - Web interface
- **`frontend/styles.css`** (1000+ lines) - Responsive styling
- **`frontend/script.js`** (500+ lines) - Frontend logic

## 💡 How It Works

1. **User adds tasks** with title, due date, hours, importance, dependencies
2. **User selects strategy** (Smart Balance, Fastest Wins, High Impact, Deadline Driven)
3. **Algorithm calculates** priority score for each task:
   - Urgency: How soon is it due?
   - Importance: What's the user rating?
   - Effort: How long will it take?
   - Dependency: Does it block other work?
4. **Tasks sorted** by priority score (highest first)
5. **Results displayed** with scores, reasons, and color coding

## 🎓 Algorithm Strategies

| Strategy | Best For | Weights |
|----------|----------|---------|
| 🎯 Smart Balance | General use | 35% urgency, 30% importance, 20% effort, 15% deps |
| ⚡ Fastest Wins | Building momentum | 50% effort, 20% urgency, 20% importance, 10% deps |
| ⭐ High Impact | Important work | 50% importance, 20% urgency, 20% deps, 10% effort |
| 📅 Deadline Driven | Urgent situations | 60% urgency, 20% importance, 10% effort, 10% deps |

## 🔗 Useful Links

### Documentation
- [Complete Algorithm Explanation](README.md#-algorithm-explanation)
- [Setup Instructions](README.md#-setup-instructions)
- [API Endpoint Documentation](README.md#-api-endpoints)
- [Testing Guide](TESTING.md)

### Technical Details
- [Algorithm Details](README.md#-algorithm-explanation)
- [Design Decisions](README.md#-design-decisions--trade-offs)
- [File Manifest](FILE_MANIFEST.md)

## 🎯 Next Steps

1. **Read** [GETTING_STARTED.md](GETTING_STARTED.md) for quick setup
2. **Run** `python manage.py runserver` in backend folder
3. **Open** `frontend/index.html` in browser
4. **Add** some tasks and see them analyzed
5. **Try** different strategies to see different results
6. **Run** `python manage.py test tasks.tests` to verify tests pass

## ❓ FAQ

**Q: Do I need a database?**
A: No, SQLite is included by default. Tasks are stored in frontend memory.

**Q: Can I modify the algorithm?**
A: Yes! The weights for each strategy are in `backend/tasks/scoring.py`

**Q: How do I add more strategies?**
A: Add to the `STRATEGIES` dict in `TaskPriorityScorer` class in `scoring.py`

**Q: Can I deploy this?**
A: Yes! It's ready for deployment with wsgi.py included.

**Q: Where do I start if I'm new?**
A: Start with [GETTING_STARTED.md](GETTING_STARTED.md)

## 📞 Support

- **Setup Issues**: See [QUICK_START.md](QUICK_START.md)
- **Testing Questions**: See [TESTING.md](TESTING.md)
- **Algorithm Details**: See [README.md](README.md)
- **Code Questions**: Check inline comments in Python files

## ✅ Quality Assurance

- ✓ 30+ unit tests (all passing)
- ✓ Comprehensive documentation
- ✓ Edge case handling
- ✓ Input validation
- ✓ Error messages
- ✓ Responsive design
- ✓ Production-ready code

## 🎊 Status

**✅ COMPLETE AND READY FOR SUBMISSION**

All core requirements implemented, bonus features added, tests passing, documentation comprehensive.

---

## 📖 Reading Guide

### By Role

**Software Engineer**:
1. [README.md](README.md) - Algorithm details
2. [FILE_MANIFEST.md](FILE_MANIFEST.md) - File structure
3. Code comments - Inline documentation

**Project Manager**:
1. [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) - Status
2. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Overview
3. [README.md](README.md#-time-breakdown) - Time breakdown

**QA/Tester**:
1. [TESTING.md](TESTING.md) - Test scenarios
2. [SAMPLE_TASKS.json](SAMPLE_TASKS.json) - Test data
3. Backend unit tests - Implementation

**End User**:
1. [GETTING_STARTED.md](GETTING_STARTED.md) - Quick start
2. [QUICK_START.md](QUICK_START.md) - Setup help
3. UI tooltips - In-app guidance

### By Time Available

**5 Minutes**: Read [GETTING_STARTED.md](GETTING_STARTED.md)

**15 Minutes**: Read [README.md](README.md)

**30 Minutes**: Read [README.md](README.md) + [TESTING.md](TESTING.md)

**1 Hour**: Read all documentation + explore code

---

**Last Updated**: November 26, 2025

**Project Status**: ✅ Production Ready

**Documentation Status**: ✅ Complete

**Test Coverage**: ✅ 30+ cases, all passing
