from django.contrib import admin
from .models import Project, Attachment
from notifications.tasks import create_notification


class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'name', 
        'owner',
        'team',
        'description',
        'client_company',
        'status', 
        'priority', 
        'start_date', 
        'end_date', 
        'active', 
        'created_at',
        'total_amount',
        'amount_spent',     
        'estimated_duration',
    )
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.owner = request.user
            verb = f'New Project Assignment: {obj.name}' 
        else:
            verb = f'Project Updated: {obj.name}' 
        
        # Save the model first
        super().save_model(request, obj, form, change)
        
        # Now send notification
        actor_username = request.user.username
        object_id = obj.id  
        
        create_notification.delay(
            actor_username=actor_username,
            verb=verb,
            object_id=object_id
        )

admin.site.register(Project, ProjectAdmin)

admin.site.register(Attachment)