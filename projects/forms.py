from dataclasses import fields
from pyexpat import model
from django import forms
#from django.contrib.auth.models import User
from tempus_dominus.widgets import DatePicker
from .models import Attachment, Project
from teams.models import Team
from .utils import STATUS_CHOICES, PRIORITY_CHOICES

class ProjectForm(forms.ModelForm):
    description = forms.CharField(
        label=False,
        required=True,
        widget=forms.Textarea(
            attrs={
                'rows': 3,
                'placeholder': "Enter project description here..."
            }
        )
    )
    name = forms.CharField(
        label=False,
        required=True,
        widget=forms.TextInput(
            attrs={'placeholder': "Enter project description here..."
            }
        )
    )
    #--owner = forms.ModelChoiceField(
    #    queryset=User.objects.filter(is_active=True),
     #   label=False,
      #  required=True,
       # widget=forms.Select(
        #    attrs={
         #       'class': 'form-control',
          #      'placeholder': "Select project owner"
           # }
       # )
    #)
    team = forms.ModelChoiceField(
        queryset=Team.objects.all(),
        widget=forms.Select(
            attrs={ 'class': 'form-control' }
        ),
        label = False,
        required=True
    )             
    
    status = forms.ChoiceField(
        choices=STATUS_CHOICES,
        widget=forms.Select(
            attrs={
                'class': 'form-control',
                'placeholder': "Select project status"    
            }
        ),
        label=False,
        required=True
    )
    priority = forms.ChoiceField(
        choices=PRIORITY_CHOICES,
        widget=forms.Select(
            attrs={
                'class': 'form-control',
                
            }
        ),
        label=False,
        required=True
    )
    
    client_company = forms.CharField(
        
        widget=forms.TextInput(
            attrs={
                'placeholder': "Enter client company name",
                'class': 'form-control'
            }
        ),
        label=False,
        required=False,
    )
    
    start_date = forms.DateTimeField(
        input_formats=['%m/%d/%Y %I:%M %p'],  # Accepts 07/23/2025 3:51 PM
        widget=DatePicker(
            attrs={
                'icon_toggle': True,
                'append': 'fa fa-calendar',
            }
        ),
        label=False,
        required=True
    )

    end_date = forms.DateTimeField(
        input_formats=['%m/%d/%Y %I:%M %p'],  # Accepts 07/23/2025 3:51 PM
        widget=DatePicker(
            attrs={
                'icon_toggle': True,
                'append': 'fa fa-calendar',
            }
        ),
        label=False,
        required=True
        )
    
    total_amount = forms.DecimalField(
        label=False,
        required=False,
    )
    
    amount_spent = forms.DecimalField(
        label=False,    
        required=False,
    )
    
    estimated_duration = forms.IntegerField(
        label=False,        
        required=False,
    )
    
    
    
    
    class Meta:
        model = Project
        fields = ['name',
                  'team', 
                  'description',
                  'client_company', 
                  'status', 
                  'priority',
                  'start_date', 
                  'end_date',
                  'total_amount',
                  'amount_spent',       
                  'estimated_duration',
                  ]

class AttachmentForm(forms.ModelForm):
     class Meta:
         model = Attachment
         fields = ["file"]