from django.urls import path
from Adminapp import views
from .views import ExportExcelCollege
from .views import ExportProfitReport

urlpatterns = [

    path('adminhome/',views.adminhome,name="adminhome"),
    path('district/',views.district,name="district"),
    path('district_process/',views.district_process,name="district_process"),
    path('viewdistrict/',views.viewdistrict,name="viewdistrict"),
    path('deletedistrict/<districtid>',views.deletedistrict,name="deletedistrict"),
    path('editdistrict/<districtid>',views.editdistrict,name="editdistrict"),
    path('location',views.location,name="location"),
    path('editlocation/<locationid>',views.editlocation,name="editlocation"),

    path('location_process',views.location_process,name="location_process"),
    path('viewlocation/',views.viewlocation,name="viewlocation"),
    path('deletelocation/<locationid>',views.deletelocation,name="deletelocation"),
    path('filllocation/',views.filllocation,name="filllocation"),
    path('feecategory',views.feecategory,name="feecategory"),
    path('feecategory_process',views.feecategory_process,name="feecategory_process"),
    path('viewfeecategory/',views.viewfeecategory,name="viewfeecategory"),
    path('editfeecategory/<categoryid>',views.editfeecategory,name="editfeecategory"),

    path('deletefeecategory/<categoryid>',views.deletefeecategory,name="deletefeecategory"),
    path('loginrequest/',views.loginrequest,name="loginrequest"),
    path('confirmcollege/<id>',views.confirmcollege,name="confirmcollege"),
    path('rejectcollege/<id>',views.rejectcollege,name="rejectcollege"),
    path('loginsponsor/',views.loginsponsor,name="loginsponsor"),
    path('confirmsponsor/<id>',views.confirmsponsor,name="confirmsponsor"),
    path('rejectsponsor/<id>',views.rejectsponsor,name="rejectsponsor"),
    path('reportcategory/',views.reportcategory,name="reportcategory"),
    path('reportsponsor/',views.reportsponsor,name="reportsponsor"),
    path('reportcollege/',views.reportcollege,name="reportcollege"),
    path('reportloccollege/', views.reportloccollege, name='reportloccollege'),
    path('get_colleges_by_location/', views.get_colleges_by_location,  name='get_colleges_by_location'),
    path('export_excel/', ExportExcelCollege.as_view(), name='export_excel'),

    path('reportpaycount/',views.reportpaycount,name="reportpaycount"),
    path('payment-report/', ExportProfitReport.as_view(), name='payment_report'),



    path('logout/',views.logout,name="logout"),










]
