from django.contrib import admin
from .models import Profile
# Register your models here.

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'profile_picture', 'bio', 'location', 'date_of_birth', 'join_date')
    search_fields = ('user__username', 'location')
    list_filter = ('join_date',)
    ordering = ('-join_date',)

