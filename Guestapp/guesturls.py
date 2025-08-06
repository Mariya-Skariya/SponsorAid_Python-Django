from django.urls import path
from Guestapp import views
urlpatterns = [

    path('login/',views.login,name="login"),
    path('login_process/',views.login_process,name="login_process"),
    path('',views.guestindex,name="guestindex"),
    path('collegereg/',views.collegereg,name="collegereg"),
    path('collegereg_process/',views.collegereg_process,name="collegereg_process"),
    path('viewpostss/',views.viewpostss,name="viewpostss"),
    path('get_colleges1/',views.get_colleges,name="get_colleges1"),
    path('viewmore/<collegeid>/',views.viewmore,name="viewmore"),
    path('sponsorreg/', views.sponsorreg, name="sponsorreg"),        
    path('sponsorreg1/<int:postid>/', views.sponsorreg1, name="sponsorreg1"),  
    path('sponsorreg_process/',views.sponsorreg_process,name="sponsorreg_process"),
    path('changepassword/',views.changepassword,name="changepassword"),







   

]
