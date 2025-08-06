from django.urls import path
from Collegeapp import views
from .views import ExportExcelPending
from .views import ExportExcelPost
from .views import ExportProfitReport


urlpatterns = [

   
    path('collegeindex/',views.collegeindex,name="collegeindex"),
    path('studentreg/',views.studentreg,name="studentreg"),
    path('header/',views.header,name="header"),
    path('viewstudent/', views.viewstudent, name="viewstudent"),
    path('get_students/', views.get_students, name="get_students"),
    path('deletestudent/<int:studentid>/', views.deletestudent, name="deletestudent"),
    path('editstudent/<int:studentid>/', views.editstudent, name="editstudent"),
    path('viewposts/', views.viewposts, name="viewposts"),
    path('get_posts/', views.get_posts, name="get_posts"),
    path('deletepost/<int:postid>/', views.deletepost, name="deletepost"),
    path('editpost/<int:postid>/', views.editpost, name="editpost"),
    
    
    path('studentreg_process/',views.studentreg_process,name="studentreg_process"),
    path('courses/',views.courses,name="courses"),
    path('viewcourses/',views.viewcourses,name="viewcourses"),
    path('deletecourse/<courseid>',views.deletecourse,name="deletecourse"),
    path('editcourse/<courseid>',views.editcourse,name="editcourse"),
    path('course_process/',views.course_process,name="course_process"),
    path('categoryamount/',views.categoryamount,name="categoryamount"),

    path('viewcategoryamount/', views.viewcategoryamount, name="viewcategoryamount"),
    path('get_category_amount/', views.get_category_amount, name="get_category_amount"),

    path('deleteamount/<int:categoryamountid>/', views.deleteamount, name="deleteamount"),
    path('editamount/<int:categoryamountid>', views.editamount, name="editamount"),

    path('get_courses/',views.get_courses,name="get_courses"),
    path('categoryamount_process/',views.categoryamount_process,name="categoryamount_process"),
    path('post/',views.post,name="post"),
    path('getstudentcount', views.getstudentcount, name="getstudentcount"),
    path('post_process', views.post_process, name="post_process"),
    
    path('viewpost/',views.viewpost,name="viewpost"),
    path('sponsor/',views.sponsor,name="sponsor"),
    path('confirmrequest/<id>',views.confirmrequest,name="confirmrequest"),
    path('assign/',views.assign,name="assign"),
    path('studentassign/<id>',views.studentassign,name="studentassign"),
    path('studentassign_process/<id>',views.studentassign_process,name="studentassign_process"),
    path('get_course_studentcount/',views.get_course_studentcount,name="get_course_studentcount"),
    path('payment/',views.payment,name="payment"),
    path('get_payment/',views.get_payment,name="get_payment"),

    path('logout/',views.logout,name="logout"),
    path('reportpending/',views.reportpending,name="reportpending"),
    path('reportpost/',views.reportpost,name="reportpost"),
    path('reportcategorycount/',views.reportcategorycount,name="reportcategorycount"),
    path('reportsponsorpay/',views.reportsponsorpay,name="reportsponsorpay"),
    path('reportdatewise/',views.reportdatewise,name="reportdatewise"),




    path('export_excel1/',ExportExcelPending.as_view(),name="export_excel1"),
    path('export_excel2/',ExportExcelPost.as_view(),name="export_excel2"),
    path('datewise_report/', ExportProfitReport.as_view(), name='datewise_report'),


    







    



    
]

   

