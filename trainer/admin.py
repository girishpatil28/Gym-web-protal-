from django.contrib import admin
from .models import Trainer

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ['user', 'specialization', 'experience_years', 'hourly_rate', 'is_available']
    list_filter = ['specialization', 'is_available']
