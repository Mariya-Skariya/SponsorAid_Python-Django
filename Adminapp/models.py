from django.db import models

# Create your models here.
class Tbl_district(models.Model):
    districtid = models.AutoField(primary_key=True)
    districtname = models.CharField(max_length=25)
class Tbl_location(models.Model):
    locationid = models.AutoField(primary_key=True)
    locationname = models.CharField(max_length=25)
    districtid = models.ForeignKey(Tbl_district,on_delete=models.CASCADE)
class Tbl_feecategory(models.Model):
    categoryid = models.AutoField(primary_key=True)
    categoryname = models.CharField(max_length=25)


