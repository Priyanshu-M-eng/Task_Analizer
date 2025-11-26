"""
URL configuration for task_analyzer project.
"""
from django.urls import path, include
from django.http import FileResponse
from django.views.decorators.http import require_http_methods
import os

@require_http_methods(["GET"])
def serve_frontend(request, filename=''):
    """Serve frontend files from the frontend directory."""
    if not filename:
        filename = 'index.html'
    
    # Frontend is in parent/frontend, not backend/frontend
    backend_dir = os.path.dirname(os.path.dirname(__file__))  # d:\...\backend
    project_root = os.path.dirname(backend_dir)  # d:\...\PriyanshuAssesment
    frontend_dir = os.path.join(project_root, 'frontend')
    file_path = os.path.join(frontend_dir, filename)
    
    # Security: prevent path traversal
    if not os.path.abspath(file_path).startswith(os.path.abspath(frontend_dir)):
        return FileResponse(open(os.path.join(frontend_dir, 'index.html'), 'rb'))
    
    # If file doesn't exist, serve index.html (for SPA routing)
    if not os.path.exists(file_path):
        file_path = os.path.join(frontend_dir, 'index.html')
    
    try:
        return FileResponse(open(file_path, 'rb'), content_type=get_content_type(file_path))
    except FileNotFoundError:
        return FileResponse(open(os.path.join(frontend_dir, 'index.html'), 'rb'), content_type='text/html')

def get_content_type(file_path):
    """Get content type based on file extension."""
    ext = os.path.splitext(file_path)[1].lower()
    content_types = {
        '.html': 'text/html',
        '.css': 'text/css',
        '.js': 'application/javascript',
        '.json': 'application/json',
        '.png': 'image/png',
        '.jpg': 'image/jpeg',
        '.gif': 'image/gif',
        '.svg': 'image/svg+xml',
    }
    return content_types.get(ext, 'application/octet-stream')

urlpatterns = [
    path('api/', include('tasks.urls')),
    path('<path:filename>', serve_frontend),
    path('', serve_frontend),
]
