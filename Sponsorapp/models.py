from django.db import models
from Guestapp.models import Tbl_login
from Adminapp.models import Tbl_location


class Tbl_sponsor(models.Model):
    sponsorid = models.AutoField(primary_key=True)
    sponsorname = models.CharField(max_length=55)
    email = models.CharField(max_length=55)
    contact = models.BigIntegerField()
    address = models.CharField(max_length=100)
    locationid = models.ForeignKey(Tbl_location,on_delete=models.CASCADE)
    loginid = models.ForeignKey(Tbl_login,on_delete=models.CASCADE)
    photo = models.ImageField(default='')



class Tbl_postrequest(models.Model):
    requestid = models.AutoField(primary_key=True)
    postid = models.ForeignKey("Collegeapp.Tbl_post",on_delete=models.CASCADE)
    sponsorid = models.ForeignKey(Tbl_sponsor,on_delete=models.CASCADE)
    studentcount = models.BigIntegerField(null=True)
    status = models.CharField(max_length=100)

class Tbl_payment(models.Model):
    payid = models.AutoField(primary_key=True)
    requestid = models.ForeignKey(Tbl_postrequest,on_delete=models.CASCADE)
    paydate = models.DateField(auto_now_add=True)
    payamount = models.BigIntegerField() 
    status = models.CharField(max_length=100)