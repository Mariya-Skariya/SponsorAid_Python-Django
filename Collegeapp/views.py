from django.views.decorators.cache import cache_control
from django.shortcuts import render
from email.message import EmailMessage
from django.db.models import Count
from django.db.models import Sum
from django.utils.timezone import make_aware, get_current_timezone
from datetime import datetime
from decimal import Decimal
import smtplib
import xlwt
from django.views.generic import View
from django.http import HttpResponse,JsonResponse
from django.shortcuts import redirect,render
from Adminapp.models import Tbl_district,Tbl_feecategory,Tbl_location
from Collegeapp.models import Tbl_student,Tbl_course,Tbl_feecategoryamount,Tbl_post
from Guestapp.models import Tbl_college
from Sponsorapp.models import Tbl_sponsor,Tbl_postrequest,Tbl_payment


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def collegeindex(request):
    logid=request.session.get('loginId')
    if logid:
        return render(request,'College/index.html')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def studentreg(request):
    logid=request.session.get('loginId')
    if logid:
        district = Tbl_district.objects.all()
        category = Tbl_feecategory.objects.all()
        loginid = request.session.get('loginId')
        college = Tbl_college.objects.filter(loginid=loginid).first()
        if college:
            course = Tbl_course.objects.filter(collegeid=college.collegeid)
        else:
            course = Tbl_course.objects.none() 
        return render(request, 'College/studentreg.html',{'district': district,'category':category,'course':course})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")

@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewstudent(request):
    logid=request.session.get('loginId')
    if logid:
        categories = Tbl_feecategory.objects.all()  # Fetch all categories
        return render(request, 'College/viewstudent.html', {'categories': categories})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def get_students(request):
    logid = request.session.get('loginId')
    if logid:
        categoryid = request.POST.get("categoryid")
        courseid = request.POST.get("courseid")

        college = Tbl_college.objects.get(loginid=request.session['loginId'])

        # Ensure 'studentid' is included in the values() query
        students = Tbl_student.objects.filter(categoryid=categoryid, collegeid=college).values("studentid", "studentname", "email", "contact")

        if categoryid == "1" and courseid:
            students = students.filter(courseid=courseid)

        data = list(students)  # Convert QuerySet to list

        return JsonResponse({"students": data})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def editstudent(request,studentid):
    logid=request.session.get('loginId')
    if logid:
        students = Tbl_student.objects.get(studentid=studentid)

        if request.method == 'POST':
            name = request.POST.get("name")
            email = request.POST.get("email")
            contact = request.POST.get("contact")
            students.studentname = name  # Directly assigning without try-except
            students.email = email  # Directly assigning without try-except
            students.contact = contact  # Directly assigning without try-except
            students.save()
            return HttpResponse("<script>alert('succesfully updated');window.location='/collegeapp/viewstudent';</script>")

        return render(request, "College/editstudent.html", {'students': students})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def deletestudent(request,studentid):
    logid=request.session.get('loginId')
    if logid:
        dob = Tbl_student.objects.get(studentid=studentid)
        dob.delete()
        return HttpResponse("<script>alert('succesfully Deleted');window.location='/collegeapp/viewstudent';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")

    
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def header(request):
    logid=request.session.get('loginId')
    if logid:
        return render(request,'College/header.html')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def courses(request):
    logid=request.session.get('loginId')
    if logid:
        return render(request,'College/courses.html')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")







@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewcourses(request):
    logid=request.session.get('loginId')
    if logid:
        college = Tbl_college.objects.get(loginid=request.session['loginId'])  # Get the college object
        
        if college:
            courses = Tbl_course.objects.filter(collegeid=college)  # Use the correct field name
        else:
            courses = []  # No courses if college_id is not provided

        return render(request, 'College/viewcourses.html', {'course': courses, 'college_id': college.collegeid})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")






@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def deletecourse(request,courseid):
    logid=request.session.get('loginId')
    if logid:
        dob = Tbl_course.objects.get(courseid=courseid)
        dob.delete()
        return HttpResponse("<script>alert('succesfully Deleted');window.location='/collegeapp/viewcourses';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")





@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def editcourse(request, courseid):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            coursename = request.POST.get("coursename")
            shortname = request.POST.get("shortname")
            
            course = Tbl_course.objects.get(courseid=courseid)
            course.coursename = coursename
            course.shortname = shortname
            course.save()
            
            return redirect('viewcourses')  # Use redirect instead of calling the function directly

        course = Tbl_course.objects.get(courseid=courseid)
        return render(request, "College/editcourse.html", {'course': course})  # Ensure 'course' is passed
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def studentreg_process(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
                sob=Tbl_student()
                sob.studentname=request.POST.get("studentname")
                sob.email=request.POST.get("email")
                sob.contact=request.POST.get("contact")
                sob.gender=request.POST.get("gender")
                sob.courseid=Tbl_course.objects.get(courseid=request.POST.get("courseid"))
                sob.categoryid=Tbl_feecategory.objects.get(categoryid=request.POST.get("categoryid"))
                sob.district=Tbl_district.objects.get(districtid=request.POST.get("districtid"))
                sob.locationid=Tbl_location.objects.get(locationid=request.POST.get("location"))
                sob.collegeid=Tbl_college.objects.get(loginid=request.session['loginId'])
                sob.status="not assigned"
                sob.save()
                return HttpResponse("<script>alert('Successfully registered');window.location='/collegeapp/studentreg';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)            
def course_process(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == "POST":
            cname = request.POST.get("coursename")  
            cshortname = request.POST.get("shortname")  # TEXTBOXNAME

            cob = Tbl_course()
            cob.coursename = cname 
            cob.shortname = cshortname  
            cob.collegeid = Tbl_college.objects.get(loginid=request.session['loginId'])
            if Tbl_course.objects.filter(coursename=cname, collegeid=cob.collegeid).exists():
                return HttpResponse("<script>alert('Already Exists...');window.location='/collegeapp/courses';</script>")
            else:
            
                cob.save()
                return HttpResponse("<script>alert('Successfully inserted');window.location='/collegeapp/viewcourses/';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def categoryamount(request):
    logid=request.session.get('loginId')
    if logid:
        category=Tbl_feecategory.objects.all()
        return render(request,'College/categoryamount.html',{'category':category})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")





@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def viewcategoryamount(request):
    logid=request.session.get('loginId')
    if logid:
        categories = Tbl_feecategory.objects.all()
        return render(request, 'College/viewcategoryamount.html',{'categories': categories})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)



def get_category_amount(request):
    logid=request.session.get('loginId')
    if logid:
        categoryid = request.POST.get('categoryid')
        courseid = request.POST.get('courseid')

        # Fetch the currently logged-in college
        college = Tbl_college.objects.get(loginid=request.session['loginId'])

        # Fetch amounts filtered by category and the logged-in college
        amounts = Tbl_feecategoryamount.objects.filter(categoryid=categoryid, collegeid=college).select_related('categoryid', 'courseid', 'collegeid')

        
        if categoryid == "1" and courseid:
            amounts = amounts.filter(courseid=courseid)

        data = []
        for item in amounts:
            data.append({
    'categoryamountid': item.categoryamountid,  # Add this line
    'categoryname': item.categoryid.categoryname,
    'collegename': item.collegeid.collegename,
    'amount': item.amount})

        return JsonResponse({'amounts': data})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")





@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def deleteamount(request, categoryamountid):
    logid = request.session.get('loginId')
    if logid:
        dob = Tbl_feecategoryamount.objects.get(categoryamountid=categoryamountid)
        dob.delete()
        return HttpResponse("<script>alert('succesfully Deleted');window.location='/collegeapp/viewstudent';</script>")
       
    else:
        return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def editamount(request,categoryamountid):
    logid=request.session.get('loginId')
    if logid:
        categoryamount = Tbl_feecategoryamount.objects.get(categoryamountid=categoryamountid)

        if request.method == 'POST':
            amount = request.POST.get("amount")
            categoryamount.amount = amount  # Directly assigning without try-except
            categoryamount.save()
            return redirect('viewcategoryamount')

        return render(request, "College/editamount.html", {'categoryamount': categoryamount})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)


def get_courses(request):
    logid=request.session.get('loginId')
    if logid:
        loginid = request.session.get('loginId')  
        college = Tbl_college.objects.filter(loginid=loginid).first()
        if college:
            courses = Tbl_course.objects.filter(collegeid=college.collegeid).values('courseid', 'coursename')
            return JsonResponse({'courses': list(courses)}, safe=False) 
        return JsonResponse({'courses': []}, safe=False)
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")






@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def categoryamount_process(request):
    logid = request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            caob = Tbl_feecategoryamount()
            collegeid = Tbl_college.objects.get(loginid=request.session['loginId'])
            caob.amount = request.POST.get("amount")
            category = Tbl_feecategory.objects.get(categoryid=request.POST.get("categoryid"))

            # Check if the category is 1, then also validate courseid
            if category.categoryid == 1:
                course = Tbl_course.objects.get(courseid=request.POST.get("courseid"))
                if Tbl_feecategoryamount.objects.filter(categoryid=category, collegeid=collegeid, courseid=course).exists():
                    return HttpResponse("<script>alert('An amount already exists for this Category and Course. If you want to change the amount, you can Edit it!');window.location='/collegeapp/categoryamount';</script>")
                caob.courseid = course  # Assign course only when categoryid is 1
            else:
                if Tbl_feecategoryamount.objects.filter(categoryid=category, collegeid=collegeid).exists():
                    return HttpResponse("<script>alert('An amount already exists for this Category. If you want to change the amount, you can Edit it!');window.location='/collegeapp/categoryamount';</script>")

            caob.categoryid = category
            caob.collegeid = collegeid
            caob.save()

            return HttpResponse("<script>alert('Successfully registered');window.location='/collegeapp/categoryamount';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def post(request):
    logid=request.session.get('loginId')
    if logid:
        category=Tbl_feecategory.objects.all()
        return render(request,'College/post.html',{'category':category})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def getstudentcount(request):
    logid=request.session.get('loginId')
    if logid:
        did = int(request.POST.get("did"))
        college = Tbl_college.objects.get(loginid=request.session['loginId'])
        
        student_count = Tbl_student.objects.filter(categoryid_id=did, collegeid=college, status='not assigned').count()
        
        post_data = {
            "description": "",
            "photo": "",
            "image_url": "",
            "studentcount": student_count,
        }

        # If category is Exam Fee (id=1), check for course selection
        if did == 1:
            courses = Tbl_course.objects.filter(collegeid=college).values("courseid", "coursename")
            post_data["courses"] = list(courses)  # Convert QuerySet to list
            return JsonResponse(post_data)

        # Fetch post for the given category and college (excluding courseid for non-Exam Fee)
        existing_post = Tbl_post.objects.filter(categoryid_id=did, collegeid=college).first()

        if existing_post:
            post_data["description"] = existing_post.postdescription
            post_data["photo"] = existing_post.photo.name if existing_post.photo else ""
            if existing_post.photo:
                post_data["image_url"] = existing_post.photo.url

        return JsonResponse(post_data)
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def get_course_studentcount(request):
    logid=request.session.get('loginId')
    if logid:
        categoryid = int(request.POST.get("categoryid"))
        courseid = int(request.POST.get("courseid"))
        college = Tbl_college.objects.get(loginid=request.session['loginId'])

        student_count = Tbl_student.objects.filter(categoryid_id=categoryid, collegeid=college, courseid_id=courseid, status='not assigned').count()

        post_data = {
            "description": "",
            "photo": "",
            "image_url": "",
            "studentcount": student_count,
        }

        # Check if a post exists for the given college, category, and course
        existing_post = Tbl_post.objects.filter(categoryid_id=categoryid, collegeid=college, courseid_id=courseid).first()

        if existing_post:
            post_data["description"] = existing_post.postdescription
            post_data["photo"] = existing_post.photo.name if existing_post.photo else ""
            if existing_post.photo:
                post_data["image_url"] = existing_post.photo.url

        return JsonResponse(post_data)
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def post_process(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            category_id = int(request.POST.get("categoryid"))
            student_count = request.POST.get("studentcount")
            description = request.POST.get("description")
            course_id = request.POST.get("courseid") if "courseid" in request.POST else None  

            student_count = int(student_count) if student_count.isdigit() and int(student_count) > 0 else 0

            if student_count <= 0:
                return HttpResponse("<script>alert('Student count is 0');window.location='/collegeapp/post';</script>")

            college = Tbl_college.objects.get(loginid=request.session['loginId'])

            if not Tbl_feecategoryamount.objects.filter(categoryid=category_id, collegeid=college).exists():
                return HttpResponse("<script>alert('No corresponding fee category amount found! Please add it first.');window.location='/collegeapp/post';</script>")

            if category_id == 1 and course_id:
                existing_post = Tbl_post.objects.filter(categoryid=category_id, collegeid=college, courseid_id=course_id).first()
            else:
                existing_post = Tbl_post.objects.filter(categoryid=category_id, collegeid=college).first()

            image = request.FILES["image"] if "image" in request.FILES else None

            if existing_post:
                existing_post.studentcount += student_count
                existing_post.postdescription = description
                if image:
                    existing_post.photo = image
                existing_post.status="Available"
                existing_post.save()
                message = "Post updated successfully"
            else:
                pob = Tbl_post(
                    postdescription=description,
                    photo=image,
                    categoryid=Tbl_feecategory.objects.get(categoryid=category_id),
                    studentcount=student_count,
                    collegeid=college,
                    courseid=Tbl_course.objects.get(courseid=course_id) if category_id == 1 and course_id else None,
                    status="Available"
                )
                pob.save()
                message = "Post inserted successfully"

            # Update students based on conditions
            if category_id == 1 and course_id:
                Tbl_student.objects.filter(categoryid_id=category_id, collegeid=college, courseid_id=course_id, status='not assigned').update(status='Assigned to post')
            else:
                Tbl_student.objects.filter(categoryid_id=category_id, collegeid=college, status='not assigned').update(status='Assigned to post')

            return HttpResponse(f"<script>alert('{message}');window.location='/collegeapp/post';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")





@cache_control(no_cache=True,must_revalidate=True,no_store=True) 
def viewposts(request):
    logid=request.session.get('loginId')
    if logid:
        categories = Tbl_feecategory.objects.all()  # Fetch all categories
        return render(request, 'College/viewposts.html', {'categories': categories})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


# @cache_control(no_cache=True,must_revalidate=True,no_store=True) 
# def get_posts(request):
#     logid=request.session.get('loginId')
#     if logid:
#         if request.method == "POST":
#             category_id = request.POST.get("categoryid")
#             course_id = request.POST.get("courseid", "")
#             college = Tbl_college.objects.get(loginid=request.session['loginId'])
#             if category_id:
#                 posts = Tbl_post.objects.filter(categoryid=category_id,collegeid=college)

#                 if course_id:  # If a course is selected, filter further
#                     posts = posts.filter(courseid=course_id)

#                 post_list = []
#                 for post in posts:
#                     post_list.append({
#                         "postid": post.postid,
#                         "studentcount": post.studentcount,
#                         "postdescription": post.postdescription,
#                         "categoryname": post.categoryid.categoryname, 
#                         "photo": post.photo.url if post.photo else ""
#                     })

#                 return JsonResponse({"posts": post_list})  # Changed "amounts" to "posts" for clarity

#         return JsonResponse({"error": "Invalid request"}, status=400)
#     else:
#         return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")








@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def get_posts(request):
    logid = request.session.get('loginId')
    if logid:
        if request.method == "POST":
            category_id = request.POST.get("categoryid")
            course_id = request.POST.get("courseid", "")
            college = Tbl_college.objects.get(loginid=request.session['loginId'])

            if category_id:
                posts = Tbl_post.objects.filter(categoryid=category_id, collegeid=college).select_related('categoryid')

                if course_id:  # If a course is selected, filter further
                    posts = posts.filter(courseid=course_id)

                post_list = []
                for post in posts:
                    post_list.append({
                        "postid": post.postid,
                        "studentcount": post.studentcount,
                        "postdescription": post.postdescription,
                        "categoryname": post.categoryid.categoryname if post.categoryid else "No Category",  # Fix here
                        "photo": post.photo.url if post.photo else ""
                    })

                return JsonResponse({"posts": post_list})

        return JsonResponse({"error": "Invalid request"}, status=400)
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")








@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def deletepost(request,postid):
    logid=request.session.get('loginId')
    if logid:
        dob = Tbl_post.objects.get(postid=postid)
        dob.delete()
        return HttpResponse("<script>alert('succesfully Deleted');window.location='/collegeapp/viewposts';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")






@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def editpost(request, postid):
    logid = request.session.get('loginId')
    if logid:
        post = Tbl_post.objects.get(postid=postid)

        if request.method == 'POST':
            description = request.POST.get("description")
            photo = request.FILES.get("image")  # Correctly fetching the uploaded image
            
            post.postdescription = description  # Updating description

            if photo:  # Only update photo if a new file is uploaded
                post.photo = photo 
            post.save()
            return HttpResponse("<script>alert('Successfully updated');window.location='/collegeapp/viewposts';</script>")

        return render(request, "College/editpost.html", {'post': post})
    else:
        return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)    
def viewpost(request):
    logid=request.session.get('loginId')
    if logid:
        college = Tbl_college.objects.get(loginid=request.session['loginId'])
        
        # Fetch posts related to the college
        posts = Tbl_post.objects.filter(collegeid=college).select_related('categoryid', 'collegeid', 'courseid')

        post_list = []
        for post in posts:
            if post.categoryid_id == 1:  # Exam Fee category
                fee_category_amount = Tbl_feecategoryamount.objects.filter(
                    categoryid=post.categoryid, collegeid=post.collegeid, courseid=post.courseid
                ).first()
                coursename = post.courseid.coursename if post.courseid else "N/A"  # Show Course for categoryid=1
            else:  # Other categories (courseid is NULL)
                fee_category_amount = Tbl_feecategoryamount.objects.filter(
                    categoryid=post.categoryid, collegeid=post.collegeid, courseid__isnull=True
                ).first()
                coursename = None  # No Course for other categories

            post_data = {
                'photo': post.photo,
                'collegename': post.collegeid.collegename,
                'categoryname': post.categoryid.categoryname,
                'postdescription': post.postdescription,
                'studentcount': post.studentcount,
                'amount': fee_category_amount.amount if fee_category_amount else "N/A",
            }

            if coursename:  # Only add course if it's Exam Fee
                post_data['coursename'] = coursename

            post_list.append(post_data)

        return render(request, 'College/viewpost.html', {'post_list': post_list})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def sponsor(request):
    logid=request.session.get('loginId')
    if logid:
        college = Tbl_college.objects.get(loginid=request.session['loginId'])
        sponsor_requests = Tbl_postrequest.objects.select_related('sponsorid', 'postid__categoryid').filter(status="requested", postid__collegeid=college)
        return render(request, 'College/sponsor.html', {'sponsor_requests': sponsor_requests})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def confirmrequest(request, id):
    logid = request.session.get('loginId')

    if logid:
        # Fetch the post request
        requests = Tbl_postrequest.objects.get(requestid=id)
        requests.status = 'accepted'
        requests.save()

       
        sponsor = requests.sponsorid
        sponsor_email = sponsor.email 
        sponsor_name = sponsor.sponsorname 

        # ✅ Fetch College & Post Details
        college = requests.postid.collegeid
        college_name = college.collegename  # College Name
        post = requests.postid

        # ✅ Get Category Details
        if post.categoryid_id == 1:  # Exam Fee (Needs course)
            fee_category_amount = Tbl_feecategoryamount.objects.filter(
                collegeid=college, categoryid=post.categoryid, courseid=post.courseid
            ).first()
            coursename = post.courseid.coursename if post.courseid else None
        else:  # Other categories (No course)
            fee_category_amount = Tbl_feecategoryamount.objects.filter(
                collegeid=college, categoryid=post.categoryid, courseid__isnull=True
            ).first()
            coursename = None

        category_display = f"{post.categoryid.categoryname} - {coursename}" if coursename else post.categoryid.categoryname

        # ✅ Send Email Notification to the Sponsor
        msg = EmailMessage()
        msg.set_content(
            f'Dear {sponsor_name},\n\n'
            f'Your sponsorship request for "{category_display}" '
            f'covering {requests.studentcount} students has been accepted by {college_name}.\n\n'
            'Please wait for the allocation of students.'
            
        )
        msg['Subject'] = "Sponsorship Request Accepted"
        msg['From'] = 'mariyaskariya2076@gmail.com'
        msg['To'] = sponsor_email  # ✅ Sending to Sponsor

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('mariyaskariya2076@gmail.com', 'aymh unqx rzdr waeh')  # Use App Password for security
            smtp.send_message(msg)

        return assign(request)

    else:
        return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def assign(request):
    logid=request.session.get('loginId')
    if logid:
        college = Tbl_college.objects.get(loginid=request.session['loginId'])
        sponsor_requests = Tbl_postrequest.objects.select_related('sponsorid', 'postid__categoryid').filter(status="accepted", postid__collegeid=college)
        return render(request, 'College/assign.html', {'sponsor_requests': sponsor_requests})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def studentassign(request, id):
    logid=request.session.get('loginId')
    if logid:
        post_request = Tbl_postrequest.objects.get(requestid=id)
        student_count = post_request.studentcount  
        college = Tbl_college.objects.get(loginid=request.session['loginId'])
        students = Tbl_student.objects.filter(collegeid=college,  categoryid=post_request.postid.categoryid,status="Assigned to post")
        return render(request, 'College/studentassign.html', {
            'student_count': student_count,
            'students': students,
            'id': id
        })
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def studentassign_process(request, id):
    logid = request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            # Fetch the post request
            post_request = Tbl_postrequest.objects.get(requestid=id)
            post_request.status = "Assigned"
            post_request.save()

            assigned_students = request.POST.getlist('assigned_students')

            # Update student status
            for student_id in assigned_students:
                student_obj = Tbl_student.objects.get(studentid=student_id)
                student_obj.status = "Assigned to sponsors"
                student_obj.sponsorid_id = post_request.sponsorid_id  
                student_obj.save()

            # Update post student count
            post = post_request.postid  
            post.studentcount -= len(assigned_students)  

            # ✅ If student count reaches 0, set status to "Unavailable"
            if post.studentcount <= 0:
                post.status = "Unavailable"

            post.save()

            # Sponsor details
            sponsor = post_request.sponsorid
            sponsor_email = sponsor.email  
            sponsor_name = sponsor.sponsorname  

            # College details
            college = post_request.postid.collegeid
            college_name = college.collegename  
            post = post_request.postid

            if post.categoryid_id == 1:  # Exam Fee (Needs course)
                fee_category_amount = Tbl_feecategoryamount.objects.filter(
                    collegeid=college, categoryid=post.categoryid, courseid=post.courseid
                ).first()
                coursename = post.courseid.coursename if post.courseid else None
            else:  # Other categories (No course)
                fee_category_amount = Tbl_feecategoryamount.objects.filter(
                    collegeid=college, categoryid=post.categoryid, courseid__isnull=True
                ).first()
                coursename = None

            category_display = f"{post.categoryid.categoryname} - {coursename}" if coursename else post.categoryid.categoryname

            # Send email notification
            msg = EmailMessage()
            msg.set_content(
                f'Dear {sponsor_name},\n\n'
                f'We are pleased to inform you that your sponsorship request for "{category_display}", '
                f'covering {len(assigned_students)} students, has been successfully processed and the students have been allocated to you.\n\n'
                'Thank you for your generous support. Please proceed with any necessary next steps as required.'
            )
            msg['Subject'] = "Sponsorship Request - Student Allocation Completed"
            msg['From'] = 'mariyaskariya2076@gmail.com'
            msg['To'] = sponsor_email  

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('mariyaskariya2076@gmail.com', 'aymh unqx rzdr waeh')  # Use App Password for security
                smtp.send_message(msg)

            return HttpResponse("<script>alert('Successfully assigned');window.location='/collegeapp/assign';</script>")

    return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")





@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def payment(request):
    logid=request.session.get('loginId')
    if logid:
        categories = Tbl_feecategory.objects.all()
        return render(request, 'College/payment.html', {'categories': categories})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def get_payment(request):
    logid = request.session.get('loginId')
    if logid:
        college = Tbl_college.objects.get(loginid=logid)
        categoryid = request.POST.get("categoryid")
        courseid = request.POST.get("courseid", "")

        # Fetch valid students under this college and category with Completed status
        students = Tbl_student.objects.filter(
            categoryid=categoryid,
            collegeid=college,
            status="Completed"
        )

        if categoryid == "1" and courseid:
            students = students.filter(courseid=courseid)

        data = []
        used_payments = {}  # Dictionary to track how many students are processed per payment

        for student in students:
            # Fetch the matching payment
            payment = Tbl_payment.objects.filter(
                requestid__postid__categoryid=student.categoryid,
                requestid__postid__collegeid=college,
                requestid__sponsorid=student.sponsorid,
                status="Paid"
            ).first()  # Only fetch one matching payment

            if payment:
                # Track used payments to avoid mismatches
                if payment.payid not in used_payments:
                    used_payments[payment.payid] = 0
                
                used_payments[payment.payid] += 1  # Count students linked to this payment

                # Calculate the per-student payment amount
                total_students = payment.requestid.studentcount
                if total_students > 0:
                    per_student_amount = payment.payamount // total_students
                else:
                    per_student_amount = payment.payamount  # Fallback (should not happen)

                data.append({
                    "payid": payment.payid,
                    "paydate": payment.paydate.strftime("%d-%m-%Y") if payment.paydate else "N/A",
                    "payamount": per_student_amount,  # ✅ Display per-student amount
                    "status": payment.status,
                    "categoryname": student.categoryid.categoryname,
                    "studentname": student.studentname,
                    "sponsorname": student.sponsorid.sponsorname if student.sponsorid else "Not Assigned"
                })

        return JsonResponse({"payments": data})
    
    else:
        return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def logout(request):
    logid=request.session.get('loginId')
    if logid:
        request.session.clear()
        return redirect('/login')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def reportpending(request):
    logid = request.session.get('loginId')

    if logid:
        # Fetch the currently logged-in college
        college = Tbl_college.objects.get(loginid=logid)

        # Fetch students assigned to sponsors
        pending_students = Tbl_student.objects.filter(collegeid=college, status="Assigned to sponsors")

        pending_list = []
        for student in pending_students:
            categoryid = student.categoryid
            courseid = student.courseid

            sponsor_name = student.sponsorid.sponsorname if student.sponsorid else "Not Assigned"
            category_name = categoryid.categoryname if categoryid else "Unknown"

            # Fetch the fee amount
            amounts = Tbl_feecategoryamount.objects.filter(categoryid=categoryid, collegeid=college)

            if categoryid.categoryid == 1 and courseid:
                amounts = amounts.filter(courseid=courseid)
            else:
                amounts = amounts.filter(courseid__isnull=True)

            fee_amount = amounts.first().amount if amounts.exists() else 0

            # Append student data to the pending list
            pending_list.append({
                "student_name": student.studentname,
                "sponsor_name": sponsor_name,
                "category_name": category_name,
                "amount": fee_amount
            })

        return render(request, 'College/reportpending.html', {'pending_list': pending_list})

    return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")



class ExportExcelPending(View):
    def get(self, request):
        college = Tbl_college.objects.get(loginid=request.session['loginId'])

        if college:
            response = HttpResponse(content_type='application/ms-excel')
            response['Content-Disposition'] = 'attachment; filename="pending_list.xls"'

            wb = xlwt.Workbook(encoding='utf-8')
            ws = wb.add_sheet('Pending List')

            # Define the column headings
            row_num = 0
            columns = ['Student Name', 'Sponsor Name', 'Category Name', 'Amount']
            for col_num, column_title in enumerate(columns):
                ws.write(row_num, col_num, column_title, xlwt.easyxf('font: bold 1'))

            # Fetch pending students under the college
            pending_students = Tbl_student.objects.filter(collegeid=college, status="Assigned to sponsors")

            for student in pending_students:
                row_num += 1
                sponsor_name = student.sponsorid.sponsorname if student.sponsorid else "Not Assigned"
                category_name = student.categoryid.categoryname if student.categoryid else "Unknown"
                categoryid = student.categoryid
                courseid = student.courseid

                # Fetch the fee amount with course filtering for category 1
                amounts = Tbl_feecategoryamount.objects.filter(categoryid=categoryid, collegeid=college)

                if categoryid.categoryid == 1 and courseid:
                    amounts = amounts.filter(courseid=courseid)
                else:
                    amounts = amounts.filter(courseid__isnull=True)

                fee_amount = amounts.first().amount if amounts.exists() else 0

                row_data = [student.studentname, sponsor_name, category_name, fee_amount]

                for col_num, cell_value in enumerate(row_data):
                    ws.write(row_num, col_num, cell_value)

            wb.save(response)
            return response

        
@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def reportpost(request):
    logid = request.session.get('loginId')
    if logid:
        # Fetch the currently logged-in college
        college = Tbl_college.objects.get(loginid=logid)

        # Fetch students assigned to a post
        post_students = Tbl_student.objects.filter(collegeid=college, status="Assigned to post")

        post_list = []
        for student in post_students:
            categoryid = student.categoryid
            courseid = student.courseid

            # Fetch the corresponding post with an image
            posts = Tbl_post.objects.filter(collegeid=college, categoryid=categoryid)

            if categoryid.categoryid == 1 and courseid:
                posts = posts.filter(courseid=courseid)
            else:
                posts = posts.filter(courseid__isnull=True)

            post = posts.first()
            post_image = post.photo.url if post and post.photo else None

            # Fetch the fee amount
            amounts = Tbl_feecategoryamount.objects.filter(categoryid=categoryid, collegeid=college)

            if categoryid.categoryid == 1 and courseid:
                amounts = amounts.filter(courseid=courseid)
            else:
                amounts = amounts.filter(courseid__isnull=True)

            amount = amounts.first().amount if amounts.exists() else 0

            # Append student data to the post list
            post_list.append({
                "student_name": student.studentname,
                "category_name": categoryid.categoryname if categoryid else "Unknown",
                "photo": post_image,
                "amount": amount
            })

        return render(request, 'College/reportpost.html', {'post_list': post_list})

    return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")



class ExportExcelPost(View):
    def get(self, request):
        college = Tbl_college.objects.get(loginid=request.session['loginId'])

        if college:
            response = HttpResponse(content_type='application/ms-excel')
            response['Content-Disposition'] = 'attachment; filename="post_report.xls"'

            wb = xlwt.Workbook(encoding='utf-8')
            ws = wb.add_sheet('Post Report')

            # Define the column headings
            row_num = 0
            columns = ['Student Name', 'Category Name', 'Post Image URL', 'Amount']
            for col_num, column_title in enumerate(columns):
                ws.write(row_num, col_num, column_title, xlwt.easyxf('font: bold 1'))

            # Fetch students assigned to a post
            post_students = Tbl_student.objects.filter(collegeid=college, status="Assigned to post")

            for student in post_students:
                row_num += 1
                categoryid = student.categoryid
                courseid = student.courseid
                category_name = categoryid.categoryname if categoryid else "Unknown"

                # Fetch the corresponding post with an image
                posts = Tbl_post.objects.filter(collegeid=college, categoryid=categoryid)

                if categoryid.categoryid == 1 and courseid:
                    posts = posts.filter(courseid=courseid)
                else:
                    posts = posts.filter(courseid__isnull=True)

                post = posts.first()
                post_image_url = post.photo.url if post and post.photo else "No Image"

                # Fetch the fee amount
                amounts = Tbl_feecategoryamount.objects.filter(categoryid=categoryid, collegeid=college)

                if categoryid.categoryid == 1 and courseid:
                    amounts = amounts.filter(courseid=courseid)
                else:
                    amounts = amounts.filter(courseid__isnull=True)

                amount = amounts.first().amount if amounts.exists() else 0

                row_data = [student.studentname, category_name, post_image_url, amount]

                for col_num, cell_value in enumerate(row_data):
                    ws.write(row_num, col_num, cell_value)

            wb.save(response)
            return response

@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def reportcategorycount(request):
    logid = request.session.get('loginId')

    if logid:
        # Fetch the currently logged-in college
        college = Tbl_college.objects.filter(loginid=logid).first()

        if college:
            labels = []
            data = []

            # Filter student count based on the logged-in college
            queryset = Tbl_student.objects.filter(collegeid=college).values('categoryid__categoryname').annotate(total_students=Count('studentid'))

            for s in queryset:
                labels.append(s['categoryid__categoryname'])
                data.append(s['total_students'])

            return render(request, 'College/reportcategorycount.html', {
                'labels': labels,
                'data': data,
            })

    return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")


@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def reportsponsorpay(request):
    logid = request.session.get('loginId')

    if logid:
        # Fetch the currently logged-in college
        college = Tbl_college.objects.filter(loginid=logid).first()

        if college:
            labels = []
            data = []

            # Aggregate total payments where post request status is "Paid"
            queryset = Tbl_payment.objects.filter(
                requestid__postid__collegeid=college, 
                requestid__status="Paid"  # Ensure only "Paid" requests are considered
            ).values('requestid__sponsorid__sponsorname')\
            .annotate(total_amount=Sum('payamount'))\
            .order_by('-total_amount')  # Highest payments first

            for sponsor in queryset:
                labels.append(sponsor['requestid__sponsorid__sponsorname'])
                data.append(sponsor['total_amount'])

            return render(request, 'College/reportsponsorpay.html', {
                'labels': labels,
                'data': data,
            })

    return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")





@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def reportdatewise(request):
    logid = request.session.get('loginId')

    if logid:  # Authentication Check
        college = Tbl_college.objects.filter(loginid=logid).first()

        if college:
            report_data = []
            from_date = request.POST.get('fromDate', None)
            to_date = request.POST.get('toDate', None)
            course_id = request.POST.get('courseid', None)  # Get course ID

            if request.method == "POST" and from_date and to_date:
                from_date = datetime.strptime(from_date, "%Y-%m-%d").date()
                to_date = datetime.strptime(to_date, "%Y-%m-%d").date()

                # Fetch all payments related to this college, within date range & status Paid
                payments = Tbl_payment.objects.filter(
                    requestid__postid__collegeid=college,
                    paydate__range=[from_date, to_date],
                    requestid__status="Paid"
                ).select_related('requestid__postid', 'requestid__sponsorid')

                processed_students = {}  # Dictionary to store latest payment date per student

                for payment in payments:
                    post = payment.requestid.postid
                    sponsor = payment.requestid.sponsorid

                    # Fetch students assigned to this sponsor & category in the college
                    students = Tbl_student.objects.filter(
                        categoryid=post.categoryid,
                        collegeid=college,
                        sponsorid=sponsor,
                        status="Completed"
                    )

                    # Apply course filter if categoryid == 1
                    if post.categoryid_id == 1 and course_id:
                        students = students.filter(courseid=course_id)

                    total_students = payment.requestid.studentcount or 1  # Prevent division by zero
                    per_student_amount = payment.payamount // total_students  # Calculate per student share

                    for student in students:
                        student_key = (student.studentid, payment.payid)  # Unique key using student ID and payment ID

                        # Check if student already exists and has a later payment date
                        if student.studentid in processed_students:
                            if payment.paydate <= processed_students[student.studentid]:
                                continue  # Skip this entry since a newer payment exists

                        # Store the latest payment date for this student
                        processed_students[student.studentid] = payment.paydate

                        report_data.append({
                            "studentname": student.studentname,
                            "sponsorname": sponsor.sponsorname if sponsor else "Not Assigned",
                            "payamount": per_student_amount,
                            "paydate": payment.paydate.strftime("%d-%m-%Y") if payment.paydate else "N/A",
                        })

            # Pass from_date and to_date to the template
            return render(request, "college/reportdatewise.html", {
                "report_data": report_data,
                "from_date": from_date.strftime("%Y-%m-%d") if from_date else "",
                "to_date": to_date.strftime("%Y-%m-%d") if to_date else ""
            })

    return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")





class ExportProfitReport(View):
    def get(self, request):
        return render(request, 'admin/College.html')

    def post(self, request):
        logid = request.session.get('loginId')

        if not logid:
            return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")

        college = Tbl_college.objects.filter(loginid=logid).first()
        if not college:
            return HttpResponse("<script>alert('Invalid college access');window.location='/login';</script>")

        from_date_str = request.POST.get('fromDate')
        to_date_str = request.POST.get('toDate')
        course_id = request.POST.get('courseid', None)  # Optional Course Filter

        if not from_date_str or not to_date_str:
            return HttpResponse("Both fromDate and toDate are required.")

        # Convert to datetime objects (dd-mm-yyyy → yyyy-mm-dd)
        from_date = datetime.strptime(from_date_str, "%Y-%m-%d").date()
        to_date = datetime.strptime(to_date_str, "%Y-%m-%d").date()

        # Make timezone-aware
        current_tz = get_current_timezone()
        from_date = make_aware(datetime.combine(from_date, datetime.min.time()), current_tz)
        to_date = make_aware(datetime.combine(to_date, datetime.max.time()), current_tz)

        # Fetch payments within the date range
        payments = Tbl_payment.objects.filter(
            requestid__postid__collegeid=college,
            paydate__range=[from_date, to_date],
            requestid__status="Paid"
        ).select_related('requestid__postid', 'requestid__sponsorid')

        report_data = []
        processed_students = {}  # Track latest payments for each student

        for payment in payments:
            post = payment.requestid.postid
            sponsor = payment.requestid.sponsorid

            # Fetch students linked to this sponsor in the same category
            students = Tbl_student.objects.filter(
                categoryid=post.categoryid,
                collegeid=college,
                sponsorid=sponsor,
                status="Completed"
            )

            # Apply course filter if applicable
            if post.categoryid_id == 1 and course_id:
                students = students.filter(courseid=course_id)

            total_students = payment.requestid.studentcount or 1  # Avoid division by zero
            per_student_amount = payment.payamount // total_students  # Amount per student

            for student in students:
                student_key = (student.studentid, payment.payid)

                # Ensure latest payment record per student
                if student.studentid in processed_students:
                    if payment.paydate <= processed_students[student.studentid]:
                        continue  

                processed_students[student.studentid] = payment.paydate

                report_data.append({
                    "studentname": student.studentname,
                    "sponsorname": sponsor.sponsorname if sponsor else "Not Assigned",
                    "payamount": per_student_amount,
                    "paydate": payment.paydate.strftime("%d-%m-%Y") if payment.paydate else "N/A",
                })

        # Generate Excel if requested
        if 'export_excel' in request.POST:
            return self.export_to_excel(report_data, from_date_str, to_date_str)

        context = {
            'from_date': from_date_str,
            'to_date': to_date_str,
            'report_data': report_data
        }
        return render(request, 'admin/reportdatewise.html', context)

    def export_to_excel(self, report_data, from_date, to_date):
        response = HttpResponse(content_type='application/vnd.ms-excel')
        filename = f"Student_Sponsor_Payment_Report_{from_date}_to_{to_date}.xls"
        response['Content-Disposition'] = f'attachment; filename="{filename}"'

        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('Payment Report')

        # Headers
        columns = ['Student Name', 'Sponsor Name', 'Amount Paid', 'Payment Date']
        for col_num, column_title in enumerate(columns):
            ws.write(0, col_num, column_title, xlwt.easyxf("font: bold on"))

        # Populate Data
        for row_num, row_data in enumerate(report_data, start=1):
            ws.write(row_num, 0, row_data['studentname'])
            ws.write(row_num, 1, row_data['sponsorname'])
            ws.write(row_num, 2, f"₹{Decimal(row_data['payamount']):.2f}")
            ws.write(row_num, 3, row_data['paydate'])

        wb.save(response)
        return response
