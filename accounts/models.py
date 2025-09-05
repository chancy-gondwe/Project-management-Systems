from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.timesince import timesince
from django.utils import timezone
from datetime import timedelta
from datetime import datetime
from phonenumber_field.modelfields import PhoneNumberField




# Create your models here.


#profile picture location
def profile_image_path_location(instance, filename):
  # get today's date YYYY-MM-DD
  today_date = datetime.now().strftime('%Y-%m-%d')
  # return the path where the image will be saved
  return "profile_pics/%s/%s/%s" % (instance.user.username, today_date, filename)



class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    job_title = models.CharField(max_length=100, blank=True, null=True)
    profile_picture = models.ImageField(upload_to=profile_image_path_location, null=True, blank=True)
    bio = models.TextField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    phone = PhoneNumberField(blank=True, null=True, unique=True) 
    date_of_birth = models.DateField(blank=True, null=True)
    join_date = models.DateTimeField(auto_now_add=True)
    
    

    def __str__(self):
        return self.user.username
    
    @property
    def profile_picture_url(self):
      try:
        image = self.profile_picture.url
      except:
        image = "https://cdn.pixabay.com/photo/2016/08/08/09/17/avatar-1577909_1280.png"
      return  image 
    
    @property
    def full_name(self):
      first_name = self.user.first_name
      last_name = self.user.last_name
      if first_name and last_name:
          return f"{first_name} {last_name}"
      return self.user.username
    #@property 
    #def join_date(self):   
    #  return timesince(self.user.date_joined)
    
    @property
    def formatted_join_date(self):
     time_diff = timezone.now() - self.join_date
     if time_diff <= timedelta(minutes=2):
        return timesince(self.join_date) + " ago"
     else:
        return self.join_date.strftime("%d %b")
  
    
#@receiver(post_save, sender=User) if the has no prifile create one
#def create_user_profile(sender, instance, created, **kwargs):
 #   if created:
  #      Profile.objects.create(user=instance)
        
        
@receiver(post_save,sender=User)
def create_user_profile(sender, instance, **kwargs):
    # if the alreday exists and if also has no profile, create one
        Profile.objects.get_or_create(user=instance)


