/**
 * Task Priority Analyzer - Frontend JavaScript
 * Handles task management, API communication, and UI interactions
 */

// ============================================================
// STATE MANAGEMENT
// ============================================================

let tasks = [];
let analyzedTasks = [];
let currentStrategy = 'smart_balance';

const API_BASE_URL = 'http://localhost:8000/api';

// Strategy descriptions
const STRATEGY_DESCRIPTIONS = {
    smart_balance: 'Balances all factors equally. Recommended for most users who want a comprehensive approach to task prioritization.',
    fastest_wins: 'Prioritizes quick, low-effort tasks. Perfect for building momentum and completing many tasks quickly.',
    high_impact: 'Prioritizes important tasks regardless of time or effort. Best when you want to focus on high-value work.',
    deadline_driven: 'Prioritizes tasks by due date. Ideal when deadlines are critical and urgency is the main concern.',
};

// ============================================================
// INITIALIZATION
// ============================================================

document.addEventListener('DOMContentLoaded', function () {
    initializeEventListeners();
    updateImportanceDisplay();
    setDefaultDueDate();
});

function initializeEventListeners() {
    // Tab switching
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', switchTab);
    });

    // Form submission
    document.getElementById('singleTaskForm').addEventListener('submit', handleAddTask);

    // Importance slider
    document.getElementById('importance').addEventListener('input', updateImportanceDisplay);

    // Strategy selection
    document.getElementById('strategySelect').addEventListener('change', (e) => {
        currentStrategy = e.target.value;
    });

    // Table checkbox
    document.getElementById('showScoreBreakdown').addEventListener('change', toggleScoreBreakdown);
}

// ============================================================
// TAB MANAGEMENT
// ============================================================

function switchTab(e) {
    const tabName = e.target.dataset.tab;

    // Update button states
    document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
    e.target.classList.add('active');

    // Update content visibility
    document.querySelectorAll('.tab-content').forEach(content => {
        content.classList.remove('active');
    });
    document.getElementById(`${tabName}-tab`).classList.add('active');
}

// ============================================================
// FORM HANDLING
// ============================================================

function setDefaultDueDate() {
    const tomorrow = new Date();
    tomorrow.setDate(tomorrow.getDate() + 1);
    const dateString = tomorrow.toISOString().split('T')[0];
    document.getElementById('dueDate').value = dateString;
}

function updateImportanceDisplay() {
    const value = document.getElementById('importance').value;
    document.getElementById('importanceValue').textContent = value;
}

function handleAddTask(e) {
    e.preventDefault();

    const formData = new FormData(e.target);
    const title = formData.get('title').trim();
    const dueDate = formData.get('due_date');
    const estimatedHours = parseFloat(formData.get('estimated_hours'));
    const importance = parseInt(formData.get('importance'));
    const dependenciesStr = formData.get('dependencies').trim();

    // Validation
    if (!title) {
        showError('Task title is required');
        return;
    }

    if (estimatedHours <= 0) {
        showError('Estimated hours must be greater than 0');
        return;
    }

    if (importance < 1 || importance > 10) {
        showError('Importance must be between 1 and 10');
        return;
    }

    // Parse dependencies
    const dependencies = dependenciesStr
        ? dependenciesStr.split(',').map(id => id.trim()).filter(id => id)
        : [];

    // Create task object
    const task = {
        id: `task_${Date.now()}`,
        title,
        due_date: dueDate,
        estimated_hours: estimatedHours,
        importance,
        dependencies,
    };

    tasks.push(task);
    updateTasksList();
    e.target.reset();
    setDefaultDueDate();
    updateImportanceDisplay();

    // Show success message
    const feedback = document.createElement('div');
    feedback.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #10b981;
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        z-index: 1000;
        animation: slideInRight 0.3s ease-in-out;
    `;
    feedback.textContent = '✓ Task added successfully!';
    document.body.appendChild(feedback);

    setTimeout(() => feedback.remove(), 3000);
}

// ============================================================
// TASK MANAGEMENT
// ============================================================

function updateTasksList() {
    const tasksList = document.getElementById('tasksList');
    const count = document.getElementById('taskCount');

    count.textContent = tasks.length;

    if (tasks.length === 0) {
        tasksList.innerHTML = '<p class="text-secondary">No tasks added yet. Add a task above to get started.</p>';
        return;
    }

    tasksList.innerHTML = tasks.map((task, index) => `
        <div class="task-item">
            <div class="task-item-content">
                <div class="task-item-title">${escapeHtml(task.title)}</div>
                <div class="task-item-meta">
                    📅 ${task.due_date} • ⏱️ ${task.estimated_hours}h • ⭐ ${task.importance}/10
                    ${task.dependencies.length > 0 ? `• 🔗 ${task.dependencies.length} dep.` : ''}
                </div>
            </div>
            <div class="task-item-actions">
                <button type="button" class="btn-remove" onclick="removeTask(${index})">Remove</button>
            </div>
        </div>
    `).join('');
}

function removeTask(index) {
    tasks.splice(index, 1);
    updateTasksList();
}

function clearTasks() {
    if (tasks.length === 0) {
        showError('No tasks to clear');
        return;
    }

    if (confirm('Are you sure you want to clear all tasks? This cannot be undone.')) {
        tasks = [];
        analyzedTasks = [];
        updateTasksList();
        hideResults();
    }
}

// ============================================================
// BULK IMPORT
// ============================================================

function importBulkTasks() {
    const jsonInput = document.getElementById('bulkJson').value.trim();

    if (!jsonInput) {
        showError('Please paste a JSON array of tasks');
        return;
    }

    try {
        const importedTasks = JSON.parse(jsonInput);

        if (!Array.isArray(importedTasks)) {
            showError('Input must be a JSON array');
            return;
        }

        // Validate and add tasks
        let addedCount = 0;
        importedTasks.forEach((task, index) => {
            try {
                // Ensure required fields
                if (!task.id) task.id = `imported_${Date.now()}_${index}`;
                if (!task.title) throw new Error('Missing title');
                if (!task.due_date) throw new Error('Missing due_date');
                if (!task.estimated_hours) throw new Error('Missing estimated_hours');
                if (task.importance === undefined) throw new Error('Missing importance');

                tasks.push(task);
                addedCount++;
            } catch (e) {
                console.warn(`Skipped invalid task at index ${index}:`, e.message);
            }
        });

        updateTasksList();
        document.getElementById('bulkJson').value = '';

        if (addedCount > 0) {
            showSuccess(`Imported ${addedCount} task(s) successfully!`);
            // Switch to single task tab
            document.querySelector('[data-tab="single"]').click();
        } else {
            showError('No valid tasks found in the JSON');
        }
    } catch (e) {
        showError(`Invalid JSON: ${e.message}`);
    }
}

// ============================================================
// API CALLS
// ============================================================

async function analyzeTasks() {
    if (tasks.length === 0) {
        showError('Please add at least one task to analyze');
        return;
    }

    showLoading();

    try {
        const response = await fetch(`${API_BASE_URL}/tasks/analyze/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                tasks,
                strategy: currentStrategy,
            }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'An error occurred');
        }

        analyzedTasks = data.tasks;
        displayResults(data);
        hideLoading();
    } catch (error) {
        hideLoading();
        showError(`Analysis failed: ${error.message}`);
    }
}

async function getSuggestions() {
    if (tasks.length === 0) {
        showError('Please add at least one task to get suggestions');
        return;
    }

    showLoading();

    try {
        const response = await fetch(`${API_BASE_URL}/tasks/suggest/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                tasks,
                strategy: currentStrategy,
            }),
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'An error occurred');
        }

        displaySuggestions(data);
        hideLoading();
    } catch (error) {
        hideLoading();
        showError(`Failed to get suggestions: ${error.message}`);
    }
}

// ============================================================
// RESULTS DISPLAY
// ============================================================

function displayResults(data) {
    const container = document.getElementById('resultsContainer');
    const table = document.getElementById('resultsTable');
    const tbody = document.getElementById('resultsBody');

    // Set strategy badge
    const strategyMap = {
        smart_balance: '🎯 Smart Balance',
        fastest_wins: '⚡ Fastest Wins',
        high_impact: '⭐ High Impact',
        deadline_driven: '📅 Deadline Driven',
    };

    document.getElementById('strategyDisplay').textContent = strategyMap[data.strategy];
    document.getElementById('strategyDescription').textContent = STRATEGY_DESCRIPTIONS[data.strategy];

    // Clear table
    tbody.innerHTML = '';

    // Add rows
    data.tasks.forEach((task, index) => {
        const scoreClass = task.priority_score >= 70 ? 'score-high' : 
                          task.priority_score >= 40 ? 'score-medium' : 'score-low';
        
        const priorityClass = task.priority_score >= 70 ? 'priority-high' : 
                             task.priority_score >= 40 ? 'priority-medium' : 'priority-low';

        const breakdownHtml = `
            <div class="score-breakdown">
                <div class="breakdown-item">
                    <span class="breakdown-label">Urgency:</span>
                    <span class="breakdown-value">${task.score_breakdown.urgency}</span>
                </div>
                <div class="breakdown-item">
                    <span class="breakdown-label">Importance:</span>
                    <span class="breakdown-value">${task.score_breakdown.importance}</span>
                </div>
                <div class="breakdown-item">
                    <span class="breakdown-label">Effort:</span>
                    <span class="breakdown-value">${task.score_breakdown.effort}</span>
                </div>
                <div class="breakdown-item">
                    <span class="breakdown-label">Dependency:</span>
                    <span class="breakdown-value">${task.score_breakdown.dependency}</span>
                </div>
            </div>
        `;

        const row = document.createElement('tr');
        row.innerHTML = `
            <td class="rank"><strong>${index + 1}</strong></td>
            <td class="title"><strong>${escapeHtml(task.title)}</strong></td>
            <td class="score">
                <span class="score-value ${scoreClass}">${task.priority_score}</span>
            </td>
            <td class="breakdown">
                ${breakdownHtml}
            </td>
            <td class="deadline">${task.due_date}</td>
            <td class="effort">${task.estimated_hours}h</td>
            <td class="importance">
                <span class="priority-badge ${priorityClass}">${task.importance}/10</span>
            </td>
            <td class="reason">
                ${task.reason}
                ${task.circular_dependency ? '<div class="task-warning">⚠️ Circular dependency</div>' : ''}
            </td>
        `;
        tbody.appendChild(row);
    });

    // Show results
    document.getElementById('emptyState').style.display = 'none';
    document.getElementById('suggestionsView').style.display = 'none';
    table.style.display = 'block';
    container.style.display = 'block';

    // Scroll to results
    setTimeout(() => container.scrollIntoView({ behavior: 'smooth' }), 100);
}

function displaySuggestions(data) {
    const container = document.getElementById('resultsContainer');
    const suggestionsView = document.getElementById('suggestionsView');
    const suggestionsList = document.getElementById('suggestionsList');

    // Set strategy info
    document.getElementById('strategyDisplay').textContent = 
        ({ smart_balance: '🎯 Smart Balance', fastest_wins: '⚡ Fastest Wins', 
           high_impact: '⭐ High Impact', deadline_driven: '📅 Deadline Driven' })[data.strategy];
    document.getElementById('strategyDescription').textContent = STRATEGY_DESCRIPTIONS[data.strategy];

    suggestionsList.innerHTML = data.suggestions.map((task, index) => {
        const scoreClass = task.priority_score >= 70 ? 'score-high' : 
                          task.priority_score >= 40 ? 'score-medium' : 'score-low';

        return `
            <div class="suggestion-card">
                <span class="suggestion-badge">Suggestion #${index + 1}</span>
                <div class="suggestion-title">${escapeHtml(task.title)}</div>
                <div class="suggestion-details">
                    <div class="detail-item">
                        <div class="detail-label">Priority Score</div>
                        <div class="detail-value ${scoreClass}" style="color: inherit;">${task.priority_score}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Due Date</div>
                        <div class="detail-value">${task.due_date}</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Effort</div>
                        <div class="detail-value">${task.estimated_hours}h</div>
                    </div>
                    <div class="detail-item">
                        <div class="detail-label">Importance</div>
                        <div class="detail-value">${task.importance}/10</div>
                    </div>
                </div>
                <div class="suggestion-reason">
                    ${task.suggestion_reason}
                </div>
            </div>
        `;
    }).join('');

    // Show results
    document.getElementById('emptyState').style.display = 'none';
    document.getElementById('resultsTable').style.display = 'none';
    suggestionsView.style.display = 'block';
    container.style.display = 'block';

    // Scroll to results
    setTimeout(() => container.scrollIntoView({ behavior: 'smooth' }), 100);
}

function toggleScoreBreakdown() {
    const isChecked = document.getElementById('showScoreBreakdown').checked;
    document.querySelectorAll('.score-breakdown').forEach(breakdown => {
        if (isChecked) {
            breakdown.classList.add('show');
        } else {
            breakdown.classList.remove('show');
        }
    });
}

function hideResults() {
    document.getElementById('resultsContainer').style.display = 'none';
    document.getElementById('emptyState').style.display = 'block';
}

// ============================================================
// UI FEEDBACK
// ============================================================

function showLoading() {
    document.getElementById('loadingState').style.display = 'block';
    document.getElementById('errorState').style.display = 'none';
    document.getElementById('resultsTable').style.display = 'none';
    document.getElementById('suggestionsView').style.display = 'none';
    document.getElementById('resultsContainer').style.display = 'block';
    document.getElementById('emptyState').style.display = 'none';
}

function hideLoading() {
    document.getElementById('loadingState').style.display = 'none';
}

function showError(message) {
    const errorState = document.getElementById('errorState');
    document.getElementById('errorMessage').textContent = message;
    errorState.style.display = 'block';
    document.getElementById('emptyState').style.display = 'none';
    document.getElementById('resultsContainer').style.display = 'block';
}

function closeError() {
    document.getElementById('errorState').style.display = 'none';
    hideResults();
}

function showSuccess(message) {
    const feedback = document.createElement('div');
    feedback.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: #10b981;
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 0.5rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        z-index: 1000;
        animation: slideInRight 0.3s ease-in-out;
    `;
    feedback.textContent = message;
    document.body.appendChild(feedback);

    setTimeout(() => feedback.remove(), 4000);
}

// ============================================================
// UTILITY FUNCTIONS
// ============================================================

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Add animation CSS
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(100px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    .text-secondary {
        color: #6b7280;
    }
`;
document.head.appendChild(style);
