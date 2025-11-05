# core/models.py
from django.db import models
from django.contrib import admin

class Project(models.Model):
    title = models.CharField(max_length=100)
    description_short = models.TextField(max_length=200)
    description_long = models.TextField(blank=True)
    features = models.JSONField(default=list) # Stores a list of features for the modal
    is_unlocked = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Portfolio Projects"

    def __str__(self):
        return self.title

class Skill(models.Model):
    category = models.CharField(max_length=50) # e.g., 'Frontend', 'Backend'
    name = models.CharField(max_length=50)
    percentage = models.IntegerField(help_text="0 to 100")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['category', 'order']
        
    def __str__(self):
        return f"{self.name} ({self.percentage}%)"

class Testimonial(models.Model):
    quote = models.TextField()
    author_name = models.CharField(max_length=50)
    author_title = models.CharField(max_length=50)

    def __str__(self):
        return f"Testimonial by {self.author_name}"

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Message from {self.name} at {self.timestamp.strftime('%Y-%m-%d %H:%M')}"