from django.urls import path
from Sponsorapp import views
from .views import chatbot_api





urlpatterns = [

    path('sponsorindex/',views.sponsorindex,name="sponsorindex"),
    path('sponsorposts/',views.sponsorposts,name="sponsorposts"),
    path('sponsor_request/',views.sponsor_request,name="sponsor_request"),
    path('sponsorlocation/',views.sponsorlocation,name="sponsorlocation"),
    path('get_colleges/',views.get_colleges,name="get_colleges"),
    path('viewmoredetails/<collegeid>/',views.viewmoredetails,name="viewmoredetails"),
    path('sponsorrequest/',views.sponsorrequest,name="sponsorrequest"),
    path('requeststatus/',views.requeststatus,name="requeststatus"),
    path('sponsorcash/',views.sponsorcash,name="sponsorcash"),
    path('get_filtered_posts/',views.get_filtered_posts,name="get_filtered_posts"),
    path('sponsorsrequest/',views.sponsorsrequest,name="sponsorsrequest"),
    path('payment/<id>/', views.payment, name='payment'),
    path('paymentprocess/', views.paymentprocess, name='paymentprocess'),
    path('logout/',views.logout,name="logout"),
    path('receipt/<int:paymentid>/', views.receipt, name='receipt'),
    path("chatbot-api/", chatbot_api, name="chatbot_api"),


    path('profile/',views.profile,name="sponsor_profile"),








    

 


]