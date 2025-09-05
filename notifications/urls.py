from django.urls import path
from .views import NotificationListView, MarkNotificationAsRead


app_name = 'notifications'

urlpatterns = [
    path('', NotificationListView.as_view(), name='notification-list'),
    path('read/<int:notification_id>/',  MarkNotificationAsRead.as_view(), name='mark_as_read'),
]