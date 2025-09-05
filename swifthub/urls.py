from django.urls import path, include
from django.contrib import admin 
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth.views import LogoutView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('projects/', include('projects.urls')),
    path('notifications/', include('notifications.urls')),
     path('tasks/', include('tasks.urls', namespace='tasks')),


    #Authentication
    path('accounts/', include('django.contrib.auth.urls'))
]

if settings.DEBUG:
  urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)