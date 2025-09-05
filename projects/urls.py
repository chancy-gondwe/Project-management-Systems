from django.urls import path
from .views import ProjectCreateView, ProjectListView, ProjectNearDueDateListView, ProjectDetailView, DeleteAttachmentView, KanbanBoardView 

app_name = 'projects'

urlpatterns = [
    path('create/', ProjectCreateView.as_view(), name='create'),
    path('list/', ProjectListView.as_view(), name='list'),
    path('near-due-date/', ProjectNearDueDateListView.as_view(), name='due-list'),
    path('<uuid:pk>/', ProjectDetailView.as_view(), name='project-detail'),
    path('delete-attachment/<int:pk>/', DeleteAttachmentView.as_view(), name='delete-attachment'),
    path('kanban-board<uuid:pk>/', KanbanBoardView.as_view(), name='kanban-board'),
    
    
]
