from django.db import models

# Create your models here.
# =========== Feature Page ========
class CoreFeature(models.Model):
    feature_title = models.CharField(max_length=55)
    feature_desc = models.TextField()
    feature_icon = models.CharField(max_length=55)

class AmazingFeature(models.Model):
    amazing_title = models.CharField(max_length=55)
    amazing_desc = models.TextField()
    amazing_icon = models.CharField(max_length=55)


class StudentLove(models.Model):
    love_title = models.CharField(max_length=55)
    love_desc =  models.TextField()

