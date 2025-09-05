from django.shortcuts import render, redirect
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.urls import reverse_lazy
from django.contrib import messages
from django.core.paginator import Paginator
from tasks.forms import TaskUpdateForm
from .models import Project, Attachment
from .forms import ProjectForm
from comments.models import Comment
from comments.forms import CommentForm
from .forms import AttachmentForm
from tasks.forms import TaskUpdateForm
from notifications.tasks import create_notification
from django.views import View
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404
import os



class ProjectCreateView(CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/projects_create.html'
    success_url = reverse_lazy('accounts:dashboard')
     
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            latest_notifications = self.request.user.notifications.unread(self.request.user)
            context['latest_notifications'] = latest_notifications[:3]
            context['notifications_count'] = latest_notifications.count()
        context['header_text'] = 'Project Add'
        context['title'] = 'Add-Project'
        return context
        
    def form_valid(self, form):
        project = form.save(commit=False)
        project.owner = self.request.user
        project.save()
        
        actor_username = self.request.user.username
        verb = f"created a new Project: {project.name}"
        object_id = project.id

        create_notification.delay(
            actor_username=actor_username,
            verb=verb, 
            object_id=object_id,
        )

        return redirect(self.success_url)
    

class ProjectListView(ListView):
    model = Project
    context_object_name = 'projects'
    template_name = 'projects/projects_list.html'
    paginate_by = 3
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            latest_notifications = self.request.user.notifications.unread(self.request.user)
            context['latest_notifications'] = latest_notifications[:3]
            context['notifications_count'] = latest_notifications.count()
        context['header_text'] = 'Project'
        context['title'] = 'All Projects'
        return context


class ProjectNearDueDateListView(ListView):
    model = Project
    context_object_name = 'projects'
    template_name = 'projects/projects_list.html'
    paginate_by = 5 
     
    def get_queryset(self):
        return Project.objects.all().due_in_two_days_or_less()
     
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            latest_notifications = self.request.user.notifications.unread(self.request.user)
            context['latest_notifications'] = latest_notifications[:3]
            context['notifications_count'] = latest_notifications.count()
        context['header_text'] = 'Due Projects'
        context['title'] = 'Projects Near Due Date'
        return context
        

class ProjectDetailView(DetailView):
    model = Project
    context_object_name = 'project'
    template_name = 'projects/project_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project = self.get_object()
        
        comments = Comment.objects.filter_by_instance(project)
        paginator = Paginator(comments, 5)
        page_number = self.request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        context['header_text'] = 'Project Detail'
        context['title'] = project.name
        context['my_company'] = 'SwiftHub'
        context['my_company_description'] = """
           Swifthub is the robust project management system that streamlines task tracking,
           team collaboration, and progress monitoring — ensuring your projects are delivered
           on time and within budget.
        """
        context['page_obj'] = page_obj
        context['comments_count'] = comments.count()
        context['comment_form'] = CommentForm()
        context['attachment_form'] = AttachmentForm()

        if self.request.user.is_authenticated:
            latest_notifications = self.request.user.notifications.unread(self.request.user)
            context['latest_notifications'] = latest_notifications[:3]
            context['notifications_count'] = latest_notifications.count()

        return context
        
    def post(self, request, *args, **kwargs):
        project = self.get_object()

        if request.user not in project.team.members.all():
            messages.warning(request, "You are not a member of this project and cannot comment or upload files.")
            return self.get(request, *args, **kwargs)

        if 'comment_submit' in request.POST:
            form = CommentForm(request.POST)
            if form.is_valid():
                comment = form.save(commit=False)
                comment.user = request.user
                comment.content_object = project
                comment.save()

                actor_username = self.request.user.username
                actor_full_name = self.request.user.profile.full_name
                verb = f"{actor_full_name} commented on {project.name}"
                object_id = project.id

                create_notification.delay(
                    actor_username=actor_username,
                    verb=verb, 
                    object_id=object_id,
                )
                messages.success(request, "Your comment has been added successfully.")
                return redirect('projects:project-detail', pk=project.pk)
            else:
                messages.warning(request, form.errors.get("comment", ["An unknown error occurred."])[0])

        if 'attachment_submit' in request.POST:
            attachment_form = AttachmentForm(request.POST, request.FILES)
            if attachment_form.is_valid():
                attachment = attachment_form.save(commit=False)
                attachment.project = project
                attachment.user = request.user
                attachment.save()
                messages.success(request, "Your file has been uploaded successfully.")
                return redirect('projects:project-detail', pk=project.pk)
            else:
                messages.error(request, "Error uploading the file, please try again later.")

        return self.get(request, *args, **kwargs)


class DeleteAttachmentView(View):
    def post(self, request, pk, *args, **kwargs):
        attachment = get_object_or_404(Attachment, pk=pk)

        # Security: Only allow project members or owner to delete
        if request.user != attachment.project.owner and request.user not in attachment.project.team.members.all():
            return HttpResponseForbidden("You are not allowed to delete this file.")

        # Delete the file from storage
        if attachment.file:
            if os.path.isfile(attachment.file.path):
                os.remove(attachment.file.path)

        # Delete the DB record
        attachment.delete()
        messages.success(request, "File deleted successfully.")
        return redirect('projects:project-detail', pk=attachment.project.pk)



class KanbanBoardView(DetailView):
    model = Project
    context_object_name = 'project'
    template_name = 'projects/kanboard.html'

    def get_context_data(self, **kwargs):
        context = super(KanbanBoardView, self).get_context_data(**kwargs)
        project = self.get_object()
        

        context['header_text'] = 'Kanban Board'
        context['title'] = f" {project.name}'s kan Board"
        

        if self.request.user.is_authenticated:
            latest_notifications = self.request.user.notifications.unread(self.request.user)
            context['latest_notifications'] = latest_notifications[:3]
            context['notifications_count'] = latest_notifications.count()
            context['is_kanban'] = True
            

            # seprate tasks by status
              
            context['backlog_tasks'] = project.tasks.filter(status="Backlog").upcoming()
            context['todo_tasks'] = project.tasks.filter(status="TO DO").upcoming()
            context['in_progress_tasks'] = project.tasks.filter(status="IN PROGRESS").upcoming()
            context['completed_tasks'] = project.tasks.filter(status="COMPLETED" ).upcoming()
            context['form'] = TaskUpdateForm()

        return context