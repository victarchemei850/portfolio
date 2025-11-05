# core/views.py
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Project, Skill, Testimonial, ContactMessage
import json

# 1. Main Page View
def index(request):
    """Renders the main index.html file."""
    # You can pass initial data here if needed, but fetching via JS API is cleaner
    return render(request, 'core/index.html')

# 2. Data Fetch API (GET)
def get_portfolio_data(request):
    """Returns structured data for JS to populate the dynamic sections."""
    data = {
        'projects': list(Project.objects.all().values()),
        'skills': list(Skill.objects.all().values()),
        'testimonials': list(Testimonial.objects.all().values()),
    }
    return JsonResponse(data)

# 3. Contact Submission API (POST)
@csrf_exempt
def submit_contact(request):
    """Handles contact message submission from the terminal form."""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            ContactMessage.objects.create(
                name=data.get('name', 'UNKNOWN'),
                email=data.get('email', 'UNKNOWN@hacker.corp'),
                subject=data.get('subject', 'Terminal Contact'),
                message=data.get('message', 'Message transmission failed.')
            )
            return JsonResponse({'status': 'success', 'message': 'Transmission successful. Message archived.'}, status=200)
        
        except json.JSONDecodeError:
            return JsonResponse({'status': 'error', 'message': 'Input Corruption. Invalid JSON payload.'}, status=400)
        except Exception:
            return JsonResponse({'status': 'error', 'message': 'System failure. Failed to archive data.'}, status=500)
    
    return JsonResponse({'status': 'error', 'message': 'Access Denied. Use POST method.'}, status=405)