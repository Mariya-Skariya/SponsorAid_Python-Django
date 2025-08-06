from django.db import models

from Guestapp.models import Tbl_college,Tbl_login



class Tbl_course(models.Model):
    courseid = models.AutoField(primary_key=True)
    coursename = models.CharField(max_length=95)
    shortname = models.CharField(max_length=55)
    collegeid = models.ForeignKey(Tbl_college,on_delete=models.CASCADE)

from Adminapp.models import Tbl_location,Tbl_feecategory

class Tbl_student(models.Model):
    studentid = models.AutoField(primary_key=True)
    studentname = models.CharField(max_length=55)
    email = models.CharField(max_length=55)
    contact = models.BigIntegerField()
    gender = models.CharField(max_length=50)
    courseid =  models.ForeignKey(Tbl_course,on_delete=models.CASCADE,default="")
    collegeid = models.ForeignKey(Tbl_college,on_delete=models.CASCADE)
    categoryid = models.ForeignKey(Tbl_feecategory,on_delete=models.CASCADE)
    locationid = models.ForeignKey(Tbl_location,on_delete=models.CASCADE)
    sponsorid = models.ForeignKey("Sponsorapp.Tbl_sponsor",on_delete=models.CASCADE,null="True")
    status = models.CharField(max_length=55)
    
class Tbl_feecategoryamount(models.Model):
    categoryamountid = models.AutoField(primary_key=True)
    categoryid = models.ForeignKey(Tbl_feecategory,on_delete=models.CASCADE)
    amount = models.BigIntegerField()
    collegeid = models.ForeignKey(Tbl_college,on_delete=models.CASCADE)
    courseid = models.ForeignKey(Tbl_course,on_delete=models.CASCADE,null="True")


class Tbl_post(models.Model):
    postid = models.AutoField(primary_key=True)
    collegeid = models.ForeignKey(Tbl_college,on_delete=models.CASCADE)
    courseid = models.ForeignKey(Tbl_course,on_delete=models.CASCADE, null=True, blank=True, default=None)
    postdescription = models.CharField(max_length=500)
    photo = models.ImageField(default='')
    categoryid = models.ForeignKey(Tbl_feecategory,on_delete=models.CASCADE)
    studentcount = models.BigIntegerField()
    status = models.CharField(max_length=50) 

