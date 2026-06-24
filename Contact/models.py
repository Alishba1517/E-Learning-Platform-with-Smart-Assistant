from django.db import models

# Create your models here.
# ========== Contact Page ========
class ContactBy(models.Model):
    contact_icon = models.CharField(max_length=55)
    contact_title = models.CharField(max_length=55)
    address1 = models.CharField(max_length=55)
    address2 = models.CharField(max_length=55)
    address3 = models.CharField(max_length=55)

class ContactDepartment(models.Model):
    department_title = models.CharField(max_length=55)
    department_icon = models.CharField(max_length=55)
    department_link = models.CharField(max_length=100)
    
