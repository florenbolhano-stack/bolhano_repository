from django.db import models

class Profile(models.Model):
    # Basic Information
    name = models.CharField(max_length=200, help_text="Your full name")
    tagline = models.CharField(max_length=500, help_text="Short description or motto")
    profile_picture = models.ImageField(upload_to='profile/', blank=True, null=True, help_text="Upload your profile picture")
    is_active = models.BooleanField(default=True, help_text="Set as active profile")
    
    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"
    
    def __str__(self):
        return self.name
    
class AboutContent(models.Model):
    content = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"About Content (Updated: {self.updated_at})"
    
    class Meta:
        verbose_name_plural = "About Content"

class Skill(models.Model):
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=10, help_text="Emoji or HTML entity")
    proficiency = models.IntegerField(help_text="Percentage (0-100)", blank=True, null=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.name

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    tools = models.CharField(max_length=500)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    github_link = models.URLField(blank=True, null=True)
    live_link = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title

class Education(models.Model):
    school_name = models.CharField(max_length=200)
    program = models.CharField(max_length=200)
    start_year = models.IntegerField()
    end_year = models.IntegerField(blank=True, null=True)
    icon = models.CharField(max_length=10, default="🎓")
    achievements = models.TextField(blank=True, null=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name_plural = "Education"
    
    def __str__(self):
        return f"{self.school_name} - {self.program}"

class ContactInfo(models.Model):
    name = models.CharField(max_length=200) 
    address = models.CharField(max_length=500)
    email = models.EmailField()
    facebook_name = models.CharField(max_length=200)
    facebook_link = models.URLField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    days_available = models.CharField(max_length=100, default="Sunday – Friday")
    hours_available = models.CharField(max_length=100, default="08:00 AM – 10:00 PM")
    
    class Meta:
        verbose_name_plural = "Contact Information"
    
    def __str__(self):
        return "Contact Information"

class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('read', 'Read'),
        ('replied', 'Replied'),
        ('archived', 'Archived'), 
    ]
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200, blank=True, default='')  
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    def __str__(self):
        return f"Message from {self.name} - {self.status}"