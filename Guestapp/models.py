from django.db import models
from Adminapp.models import Tbl_location

# Create your models here.
class Tbl_login(models.Model):
    loginid = models.AutoField(primary_key=True)
    username = models.CharField(max_length=25)
    password = models.CharField(max_length=25)
    role = models.CharField(max_length=25)
    status = models.CharField(max_length=25)

    
class Tbl_college(models.Model):
    collegeid = models.AutoField(primary_key=True)
    licenseno = models.CharField(max_length=55,default='')
    photo = models.ImageField(default='')
    collegename = models.CharField(max_length=55)
    email = models.CharField(max_length=55)
    contact = models.BigIntegerField()
    address = models.CharField(max_length=100)
    locationid = models.ForeignKey(Tbl_location,on_delete=models.CASCADE)
    loginid = models.ForeignKey(Tbl_login,on_delete=models.CASCADE)