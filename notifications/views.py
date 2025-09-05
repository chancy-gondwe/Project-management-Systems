from django.shortcuts import render
from django.shortcuts import redirect
from django.views.generic import View, ListView
from notifications.models import Notification


# Create your views here.

class MarkNotificationAsRead(View):
     def post(self, request, notification_id):
         #get the notification by id and mark it as read
         notification = Notification.objects.get(id=notification_id)
         notification.mark_as_read()
         #notification.is_read = True
         #notification.save()
         
         return redirect('notifications:notification-list') 
     
     


class NotificationListView(ListView):
    model = Notification 
    context_object_name = 'notifications'
    template_name = 'notifications/notification_list.html'
    paginate_by = 6 
    
    def get_queryset(self):
        return self.request.user.notifications.unread(self.request.user)
    
    def get_context_data(self, **kwargs):
        #latest nofications 
        if self.request.user.is_authenticated:
         
         latest_notifications =self.request.user.notifications.unread(self.request.user)
         context = super(NotificationListView, self).get_context_data(**kwargs) 
         
         context['latest_notifications'] = latest_notifications[:3]
         context['notifications_count'] = latest_notifications.count() 
         context[ 'header_text' ] = 'Notifications'
         context['title'] = 'All Notifications' 
         return context

