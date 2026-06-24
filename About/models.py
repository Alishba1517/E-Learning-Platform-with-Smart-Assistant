from django.db import models

# Create your models here.
# ======= About Page ======
class VissionMission(models.Model):
    vission_icon = models.CharField(max_length=55)
    vission_title = models.CharField(max_length=55)
    vission_desc = models.TextField()

class ActiveModule(models.Model):
     active_title = models.CharField(max_length=20)
     active_desc = models.CharField(max_length=55)

class CoreValue(models.Model):
    core_icon = models.CharField(max_length=55)
    core_title = models.CharField(max_length=55)
    core_desc = models.TextField()

class LeadershipTeam(models.Model):
    leader_img = models.ImageField(upload_to='Leadership Team/', null=None , default=None)
    leader_name = models.CharField(max_length=55)
    leader_status = models.CharField(max_length=55)
    leader_desc = models.TextField()
    linkdin_link = models.CharField(max_length=55, blank=True, null=True)
    twitter_link = models.CharField(max_length=55, blank=True, null=True)
    email_link = models.CharField(max_length=55, blank=True, null=True)
