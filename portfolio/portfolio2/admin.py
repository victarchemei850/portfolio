# core/admin.py
from django.contrib import admin
from .models import Project, Skill, Testimonial, ContactMessage

# Register all models
admin.site.register(Project)
admin.site.register(Skill)
admin.site.register(Testimonial)
admin.site.register(ContactMessage)