from django.db import models
from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey


# Create your models here.

class NotificationManager(models.Manager):
    #def notifications_for_user(self, user):
     #   return self.filter(recipient=user)
    
    def unread(self, user):
        return self.filter(is_read=False).exclude(actor=user)
    
    def read(self, user):
        return self.filter(is_read=True).exclude(actor=user)
    
    

class Notification(models.Model):
    recipient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    actor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='actions',)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    verb = models.CharField(max_length=100)
    object_id = models.CharField(max_length=100)
    content_object = GenericForeignKey('content_type', 'object_id')
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    objects = NotificationManager()

    def __str__(self):
        return f'Notification for {self.actor}: {self.verb} {self.content_object}' 
    
    class Meta:
        ordering = ['-created_at']
        
    @property
    def formatted_created_at(self):
        return self.created_at.strftime('%d %b %I:%M %p ')
    
    def mark_as_read(self):
        self.is_read = True
        self.save()
        