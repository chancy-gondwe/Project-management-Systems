from django.contrib import admin
from .models import Notification

# Register your models here.

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):  
    list_display = ('recipient', 'actor', 'verb', 'content_object', 'created_at', 'is_read')
    list_filter = ('recipient', 'actor', 'verb', 'created_at', 'is_read')
    search_fields = ('recipient__username', 'actor__username', 'verb')
    
    
    def content_object(self, obj):
        return obj.content_object
    content_object.short_description = 'Content Object'