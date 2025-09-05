from encodings.punycode import T
from django.db import models
from django.utils import timezone
from datetime import date
from django.contrib.auth.models import User
import uuid
from projects.models import Project

STATUS_CHOICES = [
   ('Backlog', 'Backlog'),
    ('TO DO', 'TO DO'),
    ('IN PROGRESS', 'IN PROGRESS'),
    ('COMPLETED', 'COMPLETED'),
]


PRIORITY_CHOICES = [
    ('LOW', 'LOW'),
    ('MEDIUM', 'MEDIUM'),
    ('HIGH', 'HIGH'),
    ('URGENT', 'URGENT'),
]


class TasksQuerySet(models.QuerySet):
   def active(self):
      return self.filter(active=True)
   
   def upcoming(self):
      return self.filter(end_date__gte=timezone.now())
   
class TaskManager(models.Manager):
   def get_queryset(self):
      return TasksQuerySet(self.model, using=self._db)
   
   def all(self):
      return self.get_queryset().active().upcoming()  
   
   
   
# Create your models here.
class Tasks(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks', default=1)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=255, unique=True)
    project = models.ForeignKey(Project, related_name='tasks', on_delete=models.CASCADE)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='Backlog')
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES, default='MEDIUM')
    start_date = models.DateField(default=date.today, null=True, blank=True)
    end_date = models.DateField(default=date.today, null=True, blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)    
    updated_at = models.DateTimeField(auto_now=True)
    
    objects = TaskManager()
    
    
    def __str__(self):
        return self.name
     
     
    class meta:
        ordering = ['-created_at']
        
        
        
    def days_until_end_date(self):  
      if self.end_date:
         #get current date
         current_date = date.today()
         #calculate the difference in days
         return (self.end_date - current_date).days 
      return None 
    
    @property
    def progress(self):
       progress_dict ={
          'TO DO': 0,
          'IN PROGRESS': 50,
          'COMPLETED': 100, 
       }
       return progress_dict.get(self.status, 0)
        
    def status_color(self):
      color_value = self.progress
      if color_value == 100:
        color = 'success'
      elif color_value >= 50:
        color = 'primary'     
      else:
        color = 'secondary'
      return color
      
      
    def priority_color(self):
     if self.priority == "LOW":
        color = 'success'
     elif self.priority == "MEDIUM":
        color = 'warning'
     elif self.priority == "HIGH":
        color = 'danger'
     elif self.priority == "URGENT":
        color = 'dark'
     else:
        color = 'secondary'    # default
     return color
