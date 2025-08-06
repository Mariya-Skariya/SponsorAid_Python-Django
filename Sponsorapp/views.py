from django.views.decorators.cache import cache_control
from django.shortcuts import get_object_or_404, render
from email.message import EmailMessage
import smtplib
from django.http import HttpResponse,JsonResponse
from django.shortcuts import redirect,render
from Adminapp.models import Tbl_district,Tbl_feecategory,Tbl_location
from Collegeapp.models import Tbl_student,Tbl_course,Tbl_feecategoryamount,Tbl_post
from Guestapp.models import Tbl_college
from Sponsorapp.models import Tbl_sponsor,Tbl_postrequest,Tbl_payment


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsorindex(request):
    logid=request.session.get('loginId')
    if logid:
        sponsor_id = request.session.get('loginId')
        sponsor_has_requested = False

        if sponsor_id:
            sponsor = Tbl_sponsor.objects.filter(loginid=sponsor_id).first()
            if sponsor:
                
                sponsor_has_requested = Tbl_postrequest.objects.filter(sponsorid=sponsor, status="view").exists()

        return render(request, 'Sponsor/index.html', {'sponsor_has_requested': sponsor_has_requested})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


# def sponsorposts(request):
#     sponsorid = request.session.get('sponsorid')
#     if sponsorid:
#         sponsor = Tbl_sponsor.objects.get(sponsorid=sponsorid)
#         postrequests = Tbl_postrequest.objects.filter(sponsorid=sponsor)
#         if postrequests.exists():
#             if postrequests.filter(status="requested").exists():
#                 return render(request, 'Sponsor/index.html', {'sponsor': sponsor})
#             else:
#                 college = postrequests.first().postid.collegeid
                
#                 post_list = []
#                 for p in postrequests:
#                     post = p.postid
                    
#                     # Fetch the corresponding fee amount
#                     if post.categoryid_id == 1:  # Exam Fee (Needs course)
#                         fee_category_amount = Tbl_feecategoryamount.objects.filter(
#                             collegeid=college, categoryid=post.categoryid, courseid=post.courseid
#                         ).first()
#                         coursename = post.courseid.coursename if post.courseid else None
#                     else:  # Other categories (No course)
#                         fee_category_amount = Tbl_feecategoryamount.objects.filter(
#                             collegeid=college, categoryid=post.categoryid, courseid__isnull=True
#                         ).first()
#                         coursename = None
                    
#                     # ✅ Display both category name & course name if available
#                     if coursename:
#                         category_display = f"{post.categoryid.categoryname} - {coursename}"
#                     else:
#                         category_display = post.categoryid.categoryname
                    
#                     post_data = {
#                         'postid': post.postid,
#                         'categoryname': category_display,  
#                         'postdescription': post.postdescription,
#                         'studentcount': post.studentcount,
#                         'amount': fee_category_amount.amount if fee_category_amount else "N/A",
#                     }
                    
#                     post_list.append(post_data)

#                 return render(request, 'Sponsor/sponsorposts.html', {
#                     'sponsor': sponsor,
#                     'postrequests': post_list,
#                     'college': college
#                 })
    
#     return render(request, 'Sponsor/index.html')
@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsorposts(request):
    logid=request.session.get('loginId')
    if logid:
        sponsorid = request.session.get('sponsorid')
        if sponsorid:
            sponsor = Tbl_sponsor.objects.get(sponsorid=sponsorid)
            postrequests = Tbl_postrequest.objects.filter(sponsorid=sponsor)

            if postrequests.exists():
                if postrequests.filter(status="requested").exists():
                    return render(request, 'Sponsor/index.html', {'sponsor': sponsor})

                # ✅ Ensure ONLY "view" status is retrieved
                view_requests = postrequests.filter(status="view")  # Filters ONLY 'view' status

                if view_requests.exists():
                    college = view_requests.first().postid.collegeid

                    post_list = []
                    for p in view_requests:  # Now only 'view' requests will be processed
                        post = p.postid

                        # Fetch the corresponding fee amount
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

                        post_data = {
                            'postid': post.postid,
                            'categoryname': category_display,  
                            'postdescription': post.postdescription,
                            'studentcount': post.studentcount,
                            'amount': fee_category_amount.amount if fee_category_amount else "N/A",
                            'status': p.status, 
                        }

                        post_list.append(post_data)

                    return render(request, 'Sponsor/sponsorposts.html', {
                        'sponsor': sponsor,
                        'postrequests': post_list,
                        'college': college
                    })

        return render(request, 'Sponsor/index.html')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsor_request(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            sponsorid = request.session.get('sponsorid')
            postid = request.POST.get("postid")
            student_count = request.POST.get("student_count")

            if postid:
                sponsor = Tbl_sponsor.objects.get(sponsorid=sponsorid)

                # ✅ Fetch only if status is "view"
                pr = Tbl_postrequest.objects.filter(sponsorid=sponsor, postid=postid, status="view").first()

                if pr:  # ✅ Only update if the post request is in "view" status
                    pr.studentcount = student_count
                    pr.status = "requested"
                    pr.save()
                    message = "Sponsorship request updated successfully"
                else:
                    message = "No eligible post request found for update"

                return HttpResponse(f"<script>alert('{message}');window.location='/sponsorapp/sponsorposts';</script>")
            else:
                return HttpResponse("<script>alert('Invalid post student count');window.location='/sponsorapp/sponsorposts';</script>")
        else:
            return HttpResponse("<script>alert('Invalid request');window.location='/sponsorapp/sponsorposts';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsorlocation(request):
    logid=request.session.get('loginId')
    if logid:
        district = Tbl_district.objects.all()
        return render(request, 'Sponsor/sponsorlocation.html',{'district': district})
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def get_colleges(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == "POST":
            locationid = request.POST.get('locationid')  
            
            if locationid:
                colleges = Tbl_college.objects.filter(locationid=locationid,loginid__status="confirmed").values('collegeid',
                    'photo', 'collegename', 'address', 'contact', 'email'
                )
                return JsonResponse({'colleges': list(colleges)}, safe=False)
        
        return JsonResponse({'colleges': []}, safe=False)
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def viewmoredetails(request, collegeid):
    logid=request.session.get('loginId')
    if logid:
        college = Tbl_college.objects.get(collegeid=collegeid)  
        post_list = Tbl_post.objects.filter(collegeid=college, status="Available")  # Filter only available posts
        category_amounts = Tbl_feecategoryamount.objects.filter(collegeid=college)
        
        return render(request, 'Sponsor/viewmoredetails.html', {
            'college': college, 
            'post_list': post_list, 
            'category_amounts': category_amounts
        })
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsorrequest(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            sponsorid = request.session.get('loginId')
            postid = request.POST.get("postid")
            student_count = request.POST.get("student_count")
            courseid = request.POST.get("courseid")  # Required for Exam Fee category

            if not (postid and student_count):
                return HttpResponse("<script>alert('Invalid post or student count');window.location='/sponsorapp/sponsorlocation';</script>")

            sponsor = Tbl_sponsor.objects.filter(loginid__loginid=sponsorid).first()
            post = Tbl_post.objects.filter(postid=postid).first()

            if not sponsor:
                return HttpResponse("<script>alert('Sponsor not found!');window.location='/sponsorapp/sponsorlocation';</script>")

            if not post:
                return HttpResponse("<script>alert('Post not found!');window.location='/sponsorapp/sponsorlocation';</script>")

            if post.categoryid_id == 1 and not courseid:
                return HttpResponse("<script>alert('Course selection is required for Exam Fee!');window.location='/sponsorapp/sponsorlocation';</script>")

            Tbl_postrequest.objects.create(
                sponsorid=sponsor,
                postid=post,
                studentcount=student_count,
                status="requested"
            )

            return HttpResponse("<script>alert('Sponsorship request submitted successfully');window.location='/sponsorapp/sponsorlocation';</script>")

        return HttpResponse("<script>alert('Invalid request');window.location='/sponsorapp/sponsorlocation';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsorcash(request):
    logid=request.session.get('loginId')
    if logid:
        return render(request, 'Sponsor/sponsorcash.html')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")



@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def get_filtered_posts(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            amount_range = request.POST.get("amount_range")

            if not amount_range:
                return HttpResponse("<script>alert('Invalid amount range');window.location='/sponsorapp/sponsorlocation';</script>")

            # Directly split and convert amount range
            min_amount, max_amount = map(int, amount_range.split("-"))

            matching_posts = []
            
            # **Filter only posts with status "Available"**
            posts = Tbl_post.objects.filter(status="Available")  

            for post in posts:
                # If categoryid is 1, filter with courseid, else ignore courseid
                if post.categoryid.categoryid == 1:
                    fee_category_amounts = Tbl_feecategoryamount.objects.filter(
                        categoryid=post.categoryid,
                        collegeid=post.collegeid,
                        courseid=post.courseid  # Include course ID
                    )
                    course_name = post.courseid.coursename if post.courseid else "N/A"  # Show only for categoryid=1
                else:
                    fee_category_amounts = Tbl_feecategoryamount.objects.filter(
                        categoryid=post.categoryid,
                        collegeid=post.collegeid,
                        courseid__isnull=True  
                    )
                    course_name = ""  

                # Check if the amount falls within the given range
                for fee_category_amount in fee_category_amounts:
                    if min_amount <= fee_category_amount.amount <= max_amount:
                        matching_posts.append({
                            "postid": post.postid,
                            "collegename": post.collegeid.collegename,
                            "categoryname": post.categoryid.categoryname,
                            "coursename": course_name,  # Empty for categories other than 1
                            "postdescription": post.postdescription,
                            "studentcount": post.studentcount,
                            "amount": fee_category_amount.amount,
                            "photo_url": post.photo.url if post.photo else "/static/default-image.jpg",
                        })

            return JsonResponse(matching_posts, safe=False)
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")




@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def sponsorsrequest(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == 'POST':
            sponsorid = request.session.get('loginId')
            postid = request.POST.get("postid")
            student_count = request.POST.get("student_count")
            #return HttpResponse(sponsorid)
            
            if postid and student_count:
            
                
                Tbl_postrequest.objects.create(
                    sponsorid=Tbl_sponsor.objects.get(loginid__loginid=sponsorid),
                    postid=Tbl_post.objects.get(postid=postid),
                    studentcount=student_count,
                    status="requested"
                )
                message = "Sponsorship request submitted successfully"
                return HttpResponse(f"<script>alert('{message}');window.location='/sponsorapp/sponsorcash';</script>")
            else:
                return HttpResponse("<script>alert('Invalid post or student count');window.location='/sponsorapp/sponsorcash';</script>")
        else:
            return HttpResponse("<script>alert('Invalid request');window.location='/sponsorapp/sponsorcash';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")











# @cache_control(no_cache=True,must_revalidate=True,no_store=True)
# def requeststatus(request):
#     logid=request.session.get('loginId')
#     if logid:
#         sponsor_id = request.session.get('loginId')
#         if not sponsor_id:
#             return HttpResponse("<script>alert('Session expired. Please log in again.');window.location='/login/';</script>")
        
#         sponsor = Tbl_sponsor.objects.get(loginid=sponsor_id)

        
#         requests = Tbl_postrequest.objects.filter(sponsorid=sponsor).select_related(
#             'postid__collegeid', 'postid__categoryid', 'postid__courseid'
#         )

#         for req in requests:
#             student_count = req.studentcount or 0  

        
#             if req.postid.categoryid.categoryid == 1 and req.postid.courseid:
#                 category_amount = Tbl_feecategoryamount.objects.filter(
#                     categoryid=req.postid.categoryid,
#                     collegeid=req.postid.collegeid,
#                     courseid=req.postid.courseid
#                 ).first()
#             else:
#                 category_amount = Tbl_feecategoryamount.objects.filter(
#                     categoryid=req.postid.categoryid,
#                     collegeid=req.postid.collegeid
#                 ).first()

#             amount_per_student = category_amount.amount if category_amount and category_amount.amount is not None else 0
            
#             req.request_total = int(student_count) * int(amount_per_student)


#         return render(request, 'Sponsor/requeststatus.html', {'requests': requests})
#     else:
#         return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")

















@cache_control(no_cache=True, must_revalidate=True, no_store=True)
def requeststatus(request):
    logid = request.session.get('loginId')
    if logid:
        sponsor_id = request.session.get('loginId')
        if not sponsor_id:
            return HttpResponse("<script>alert('Session expired. Please log in again.');window.location='/login/';</script>")

        sponsor = Tbl_sponsor.objects.get(loginid=sponsor_id)

        requests = Tbl_postrequest.objects.filter(sponsorid=sponsor).select_related(
            'postid__collegeid', 'postid__categoryid', 'postid__courseid'
        )

        for req in requests:
            student_count = req.studentcount or 0  

            # Determine fee category amount based on category and course
            if req.postid.categoryid.categoryid == 1 and req.postid.courseid:
                category_amount = Tbl_feecategoryamount.objects.filter(
                    categoryid=req.postid.categoryid,
                    collegeid=req.postid.collegeid,
                    courseid=req.postid.courseid
                ).first()
            else:
                category_amount = Tbl_feecategoryamount.objects.filter(
                    categoryid=req.postid.categoryid,
                    collegeid=req.postid.collegeid
                ).first()

            amount_per_student = category_amount.amount if category_amount and category_amount.amount is not None else 0
            req.request_total = int(student_count) * int(amount_per_student)

            # Get the latest payment related to this request (if available)
            payment = Tbl_payment.objects.filter(requestid=req).order_by('-paydate').first()
            req.payment_id = payment.payid if payment else None
            req.payment_status = payment.status if payment else "Pending"

        return render(request, 'Sponsor/requeststatus.html', {'requests': requests})
    else:
        return HttpResponse("<script>alert('Authentication Required. Login first');window.location='/login';</script>")







def receipt(request, paymentid=None):
    if paymentid:
        try:
            payment = Tbl_payment.objects.select_related('requestid__sponsorid', 'requestid__postid').get(payid=paymentid)
        except Tbl_payment.DoesNotExist:
            return HttpResponse("<script>alert('Invalid Payment ID');window.location='/requeststatus/';</script>")

        return render(request, 'Sponsor/receipt.html', {'payment': payment})
    else:
        return HttpResponse("<script>alert('No Payment ID Provided');window.location='/requeststatus/';</script>")





@cache_control(no_cache=True,must_revalidate=True,no_store=True)

def payment(request, id): 
    logid=request.session.get('loginId')
    if logid: # Accept request_id from URL
        sponsor = Tbl_sponsor.objects.get(loginid=request.session['loginId'])
        post_request = Tbl_postrequest.objects.get(requestid=id)  

        # Calculate total amount for the selected request
        student_count = post_request.studentcount

        # Fetch the fee amount based on the category
        if post_request.postid.categoryid.categoryid == 1 and post_request.postid.courseid:
            category_amount = Tbl_feecategoryamount.objects.filter(
                categoryid=post_request.postid.categoryid,
                collegeid=post_request.postid.collegeid,
                courseid=post_request.postid.courseid
            ).first()
        else:
            category_amount = Tbl_feecategoryamount.objects.filter(
                categoryid=post_request.postid.categoryid,
                collegeid=post_request.postid.collegeid
            ).first()

        # Calculate total amount
        amount_per_student = category_amount.amount if category_amount else 0
        total_amount = int(student_count) * int(amount_per_student)

        return render(request, 'Sponsor/payment.html', {
            'sponsor_name': sponsor.sponsorname,  
            'total_amount': total_amount,
            'post_request': post_request  
        })
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")


@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def paymentprocess(request):
    logid=request.session.get('loginId')
    if logid:
        if request.method == "POST":
            total_amount = request.POST.get("amount")
            request_id = request.POST.get("post_request")

            if not total_amount or not total_amount.isdigit():
                return HttpResponse("<script>alert('Invalid amount');window.location='/sponsorapp/payment';</script>")

            request_obj = Tbl_postrequest.objects.get(requestid=request_id)

            print("Category ID:", request_obj.postid.categoryid)

            request_obj.status = "Paid"
            request_obj.save()

            category_id = request_obj.postid.categoryid if isinstance(request_obj.postid.categoryid, int) else request_obj.postid.categoryid.categoryid

            students = Tbl_student.objects.filter(
                sponsorid=request_obj.sponsorid,
                categoryid=category_id,
                collegeid=request_obj.postid.collegeid
            )

            if request_obj.postid.courseid:
                students = students.filter(courseid=request_obj.postid.courseid)

            students.update(status="Completed")

            # ✅ Check if a payment record already exists before inserting
            payment_record, created = Tbl_payment.objects.get_or_create(
                requestid=request_obj,
                defaults={"payamount": int(total_amount), "status": "Paid"}
            )

            if not created:
                # If payment record already exists, update the amount & status
                payment_record.payamount = int(total_amount)
                payment_record.status = "Paid"
                payment_record.save()

            # ✅ Fetch Sponsor & College Details
            sponsor = request_obj.sponsorid
            sponsor_email = sponsor.email
            sponsor_name = sponsor.sponsorname

            college = request_obj.postid.collegeid
            college_email = college.email
            college_name = college.collegename

            post = request_obj.postid
            student_count = students.count()

            category_display = (
                f"{post.categoryid.categoryname} - {post.courseid.coursename}"
                if post.courseid else post.categoryid.categoryname
            )

            # ✅ Send Email Notification to the College
            msg = EmailMessage()
            msg.set_content(
                f'Dear {college_name},\n\n'
                f'We are pleased to inform you that {sponsor_name} has successfully completed the payment '
                f'for the sponsorship of "{category_display}" covering {student_count} students.\n\n'
                'The sponsorship process has been finalized, and the payment has been processed.\n\n'
                'Best regards,\n'
                'Sponsorship Management Team'
            )
            msg['Subject'] = "Payment Successfully Completed"
            msg['From'] = 'merlinvb19@gmail.com'
            msg['To'] = college_email

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login('merlinvb19@gmail.com', 'bxzutvrveubkmbpf')  # Use App Password for security
                smtp.send_message(msg)

            return HttpResponse("<script>alert('Payment successful!');window.location='/sponsorapp/requeststatus';</script>")

        return HttpResponse("<script>alert('Invalid request');window.location='/sponsorapp/payment';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")











  






@cache_control(no_cache=True,must_revalidate=True,no_store=True)
def logout(request):
    logid=request.session.get('loginId')
    if logid:
        logid=request.session.get('loginId')
        if logid:
            request.session.clear()
            return redirect('/login')
        else:
            return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")










# import json
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt

# @csrf_exempt
# def chatbot_api(request):
#     if request.method == "POST":
#         data = json.loads(request.body)
#         user_message = data.get("message", "")

#         # Basic chatbot responses (Replace this with AI later)
#         if "hello" in user_message.lower():
#             bot_response = "Hi there! How can I help you?"
#         elif "sponsorship" in user_message.lower():
#             bot_response = "We provide sponsorship opportunities. What do you need help with?"
#         else:
#             bot_response = "I'm not sure how to answer that. Try asking about sponsorship."

#         return JsonResponse({"response": bot_response})

#     return JsonResponse({"response": "Invalid request."})



import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Define chatbot responses
responses = {
    "hello": "Hi there! How can I help you?",
    "hii": "Hello! What do you need assistance with?",
    "secure": "Your information is secure with us. We use encryption to protect your data.",
   
    "hey": "Hey! How can I assist you today?",
    "help": "Sure! How can I assist you?",
    "sponsor": "SponsorAid is a way to support our stydents to coup with their educational expenditure. How can I assist you?",
    
    
    "sponsoraid": "SponsorAid is a way to support our stydents to coup with their educational expenditure. How can I assist you?",
    "profit" : "Your contribution helps students with their educational expenses. We aim to make a positive impact 😊",
    "sponsorship process": "The sponsorship process involves selecting a category,sending request, making a payment, and downloading reciepts .",


    "Tell me about sponsorship": "We provide sponsorship opportunities. What would you like to know?",
    "sponsorship details": "We offer various sponsorship packages. Please specify your interest.",
    "category": "our categories include Exam Fee,Books & Study Materials fee,Bus Fee,Hostel Fee, Tuition Fee, and more. Which one are you interested in?",
    "exam fee": "Exam Fee sponsorship covers the costs associated with examinations.",
    "tuition fee": "Tuition Fee sponsorship helps students with their educational expenses.",
    "books": "Books & Study Materials Fee sponsorship provides students with necessary study materials.",
    "study materials": "Books & Study Materials Fee sponsorship provides students with necessary study materials.",
    "bus fee": "Bus Fee sponsorship covers transportation costs for students.",
    "hostel fee": "Hostel Fee sponsorship helps students with accommodation costs.",
    "student count": "U can specify the number of students you wish to sponsor at the time u send request.",
    "payment": "Payment can be made through credit/debit cards, using online payment gateways included in our website.",

    "payment methods": "Payment can be made through credit/debit cards, using online payment gateways included in our website.",
    "security": "Your payment information is secure with us. We use encryption to protect your data.And we provide tansaction recipt after every payment.",
    "transpiracy": "We maintain transparency in our sponsorship process. You can track your sponsorship status and we provide your recipt after payment.",
    "receipt": "You will receive a receipt through SponsorAid after your payment is processed. You can simply download it from our website.",
    "college": "We work with various colleges. Please check  the colleges according to your preference.",
    "colleges": "We work with various colleges. Please check  the colleges according to your preference.",
    "problem": "If you encounter any issues, please contact our support team @ +91-9847319590 or sponsoraid@gmail.com",
    "issue": "If you encounter any issues, please contact our support team @ +91-9847319590 or sponsoraid@gmail.com",
    "contact us": "If you have any questions, please reach out to our support team at +91-9847319590 or email us at sponsoraid@gmail.com.",
    "sponsorship status": "You can check your sponsorship status through our portal.",
    

    "status": "You can check your sponsorship status through our portal.",
    "see the status": "You can check your sponsorship status through our request status link.",
    "help": "How can I assist you further?",
    "thank you": "You're welcome! If you have any more questions, feel free to ask.",
    "thanks": "You're welcome! If you have any more questions, feel free to ask.",
    "goodbye": "Goodbye! Have a great day!",
    "bye": "Goodbye! Have a great day!",
    "student details": "we are not able to publish the student record due to privacy concerns.",
    "student record": "we are not able to publish the student record due to privacy concerns.",


    "sponsorship": "We offer sponsorship opportunities. What would you like to know?",
    "apply": "You can apply for sponsorship by selecting a category and sending request.A confirmation mail will be recived after accepting your request to the regestered email.",
    "contact": "You can reach us at sponsoraid@gmail.com.",
    "bye": "Goodbye! Have a great day!",
     "hi": "Hello! What do you need assistance with?",
}

@csrf_exempt
def chatbot_api(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            user_message = data.get("message", "").lower()

            # Search for a matching response
            for key in responses:
                if key in user_message:
                    bot_response = responses[key]
                    break
            else:
                bot_response = "I'm not sure how to respond to that. Try asking about sponsorship."

            return JsonResponse({"response": bot_response})

        except json.JSONDecodeError:
            return JsonResponse({"response": "Invalid request format."})

    return JsonResponse({"response": "Invalid request method."})




def profile(request):
    logid = request.session.get('loginId')
    if logid:
        sponsor = Tbl_sponsor.objects.get(loginid=logid)
        districts = Tbl_district.objects.all()
        locations = Tbl_location.objects.filter(districtid=sponsor.locationid.districtid)
        return render(request, 'Sponsor/profileedit.html', {
            'sponsor': sponsor,
            'districts': districts,
            'locations': locations
        })
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")
