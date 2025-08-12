from django.contrib import admin
from .models import GymInfo, GymImage, ContactSubmission

@admin.register(GymInfo)
class GymInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'email', 'established_year']

@admin.register(GymImage)
class GymImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_featured', 'created_at']
    list_filter = ['is_featured', 'created_at']

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'submitted_at']
    readonly_fields = ['submitted_at']
    list_filter = ['submitted_at']
