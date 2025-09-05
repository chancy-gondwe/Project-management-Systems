from celery import shared_task
from django.core.mail import send_mail  
from django.utils import timezone
from projects.models import Project 
from .models import Notification
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType


@shared_task
def create_notification(actor_username, verb, object_id):
    #Create a notification for the user when a project is created.
    print("Sending due notifications...")
    try:
        actor = User.objects.get(username=actor_username)
        content_type = ContentType.objects.get_for_model(Project)
        project = Project.objects.get(id=object_id)
        # Create the notification instance 
        
        #get all team members of the project excluding the owner 
        members = project.team.members.exclude(id=project.owner.id)    
        
        for recipient in members:
         notification = Notification.objects.create(
            actor=actor,
            recipient=recipient,
            verb=verb,
            content_type=content_type,
            content_object=project,
            is_read=False,
        )
        return notification.verb

    except User.DoesNotExist:
        return "User not found"
    except ContentType.DoesNotExist:
        return "ContentType not found"
    except Project.DoesNotExist:
        return "Project not found"
    
    
    
    
@shared_task
def notify_teams_due_projects_taks():
    project_due_soon = Project.objects.due_in_two_days_or_less()
    
    for project in project_due_soon:
        verb = f"Reminder: The Project '{project.name}' is due soon."
        actor_username = project.owner.username
        
        members = project.team.members.all()
        for member in members:
            create_notification.delay(
                actor_username = actor_username,
                verb = verb,
                object_id = project.id
            )
        