from django.contrib import admin
from .models import Team

# Register your models here.

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin): 
    list_display = ('name', 'team_leader', 'created_by', 'created_at')
    search_fields = ('name', 'description', 'team_leader__username', 'created_by__username') 