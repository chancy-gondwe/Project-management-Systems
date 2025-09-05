from django.db import models
from django.utils import timezone
from datetime import date, timedelta
from django.contrib.auth.models import User
import uuid
from teams.models import Team
from .utils import STATUS_CHOICES, PRIORITY_CHOICES


class ProjectsQuerySet(models.QuerySet):
    def active(self):
        return self.filter(active=True)

    def upcoming(self):
        return self.filter(end_date__gte=timezone.now())

    def due_in_two_days_or_less(self):
        today = timezone.now().date()
        two_days_from_today = today + timedelta(days=2)
        return self.active().upcoming().filter(end_date__lte=two_days_from_today)


class ProjectManager(models.Manager):
    def get_queryset(self):
        return ProjectsQuerySet(self.model, using=self._db)

    def all(self):
        return self.get_queryset().active().upcoming()

    def due_in_two_days_or_less(self):
        return self.get_queryset().active().due_in_two_days_or_less()


class Project(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects', default=1)
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='projects', default=1)
    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True, null=True)
    client_company = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='TO DO')
    priority = models.CharField(max_length=50, choices=PRIORITY_CHOICES, default='MEDIUM')

    # Budget details
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0.00, blank=True, null=True)
    amount_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0.00, blank=True, null=True)
    estimated_duration = models.IntegerField(blank=True, null=True, help_text="Estimated duration in days")

    start_date = models.DateField(default=date.today)
    end_date = models.DateField(default=date.today)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = ProjectManager()

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['-created_at']

    def days_until_end_date(self):
        if self.end_date:
            current_date = date.today()
            return (self.end_date - current_date).days
        return None

    @property
    def progress(self):
        progress_dict = {
            'TO DO': 0,
            'IN PROGRESS': 50,
            'COMPLETED': 100,
        }
        return progress_dict.get(self.status, 0)

    @property
    def status_color(self):
        color_value = self.progress
        if color_value == 100:
            return 'success'
        elif color_value >= 50:
            return 'primary'
        return 'secondary'

    def priority_color(self):
        if self.priority == "LOW":
            return 'success'
        elif self.priority == "MEDIUM":
            return 'warning'
        elif self.priority == "HIGH":
            return 'danger'
        elif self.priority == "URGENT":
            return 'dark'
        return 'secondary'


# project file location
def project_attachment_path_location(instance, filename):
    today_date = timezone.now().strftime('%Y-%m-%d')
    return f"attachments/{instance.project.name}/{today_date}/{filename}"


class Attachment(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='attachments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='attachments')
    file = models.FileField(upload_to=project_attachment_path_location)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'attachment by {self.user.username} on {self.project.name}'
