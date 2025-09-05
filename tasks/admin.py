from django.contrib import admin
from .models import Tasks

@admin.register(Tasks)
class TasksAdmin(admin.ModelAdmin):
    list_display = (
        'name', 
        'project', 
        'owner',
        'status', 
        'priority', 
        'start_date', 
        'end_date', 
        'active', 
        'created_at'
    )
