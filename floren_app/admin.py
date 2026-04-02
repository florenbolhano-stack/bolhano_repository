from django.contrib import admin
from .models import AboutContent, Skill, Profile, Project, Education, ContactInfo, ContactMessage
from django.utils.html import format_html
from django.utils.timezone import localtime
from .models import ContactInfo, ContactMessage

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'tagline', 'profile_picture']

@admin.register(AboutContent)
class AboutContentAdmin(admin.ModelAdmin):
    list_display = ('updated_at',)
    
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'proficiency', 'order')
    list_editable = ('proficiency', 'order')
    
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'tools', 'order')
    list_editable = ('order',)
    
@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('school_name', 'program', 'start_year', 'end_year', 'order')
    list_editable = ('order',)
    
@admin.register(ContactInfo)
class ContactInfoAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'phone', 'facebook_name', 'days_available', 'hours_available')
    search_fields = ('email', 'facebook_name', 'phone', 'address')
    list_filter = ('days_available',)
    list_per_page = 20
    fieldsets = (
        ('Contact Details', {
            'fields': ('address', 'email', 'phone')
        }),
        ('Social Media', {
            'fields': ('facebook_name', 'facebook_link')
        }),
        ('Availability', {
            'fields': ('days_available', 'hours_available')
        }),
    )

# ─────────────────────────────────────────────
#  CONTACT MESSAGES  (incoming)
# ─────────────────────────────────────────────

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'subject', 'status', 'sent_at')
    list_filter = ('status', 'sent_at')
    search_fields = ('name', 'email', 'message', 'subject')
    readonly_fields = ('sent_at',)
    ordering = ('-sent_at',)
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'subject')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Metadata', {
            'fields': ('sent_at',),
            'classes': ('collapse',)
        }),
    )