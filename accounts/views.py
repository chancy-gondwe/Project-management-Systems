from atexit import register
from django.shortcuts import redirect, render
from django.views.generic import View, ListView
from projects.models import Project
from tasks.models import Tasks
from django.contrib.auth.decorators import login_not_required
from accounts.models import Profile
#from notifications.models import Notification
from teams.models import Team
from django.contrib import messages
from .forms import RegisterForm


#user Registrations
@login_not_required
def RegisterView(request):
    if request.method == "POST":
       form = RegisterForm(request.POST)
       if form.is_valid():
           user = form.save()
           messages.success(request, 'Registration is succesful')
           return redirect('login')
       else:
           messages.error(request,"please collect the erros below")

    else:
        form=RegisterForm()

    return render(request, 'registration/register.html', {"form":form})


# Create your views here.
class DashboardView(View):

    def get(self, request, *args, **kwargs):
        latest_projects = Project.objects.all()
        latest_tasks = Tasks.objects.all()
        latest_members = Profile.objects.all()
        latest_teams = Team.objects.all()
        

        latest_notifications = []
        notifications_count = 0

        if request.user.is_authenticated:
            latest_notifications =request.user.notifications.unread(request.user)
            notifications_count = latest_notifications.count()

        context = {
            'latest_projects': latest_projects[:5],
            'latest_projects_count': latest_projects.count(),
            'latest_tasks': latest_tasks[:5],
            'latest_tasks_count': latest_tasks.count(),
            'latest_members': latest_members[:8],
            'latest_members_count': latest_members.count(),
            'projects_near_due_date': latest_projects.due_in_two_days_or_less()[:5],
            'latest_notifications': latest_notifications[:5],
            'notifications_count': notifications_count,
            'latest_teams': latest_teams[:5],
            'header_text': 'Dashboard',
            'title': 'Dashboard', 
            'latest_teams_count': latest_teams.count(),
        }

        return render(request, 'accounts/dashboard.html', context)
    
    
class MembersListView(ListView):
    model = Profile 
    context_object_name = 'members'
    template_name = 'accounts/profile_list.html'
    paginate_by = 3 
    
    def get_context_data(self, **kwargs):
        #latest nofications 
        if self.request.user.is_authenticated:
         
         latest_notifications =self.request.user.notifications.unread(self.request.user)
         context = super(MembersListView, self).get_context_data(**kwargs) 
         
         context['latest_notifications'] = latest_notifications[:3]
         context['notifications_count'] = latest_notifications.count() 
         context[ 'header_text' ] = 'Members'
         context['title'] = 'Members List' 
         return context

