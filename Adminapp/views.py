from django.shortcuts import render
from email.message import EmailMessage
import smtplib
from django.db.models import Count
from django.db.models import Sum
import xlwt
from django.views.generic import View
from django.http import HttpResponse,JsonResponse
from django.shortcuts import redirect,render
from Adminapp.models import Tbl_district,Tbl_location,Tbl_feecategory
from Collegeapp.models import Tbl_student
from Guestapp.models import Tbl_college,Tbl_login
from Sponsorapp.models import Tbl_sponsor,Tbl_payment



def adminhome(request):
    # Data for Student Categories
    student_labels = []
    student_data = []

    student_queryset = Tbl_student.objects.values('categoryid__categoryname')\
        .annotate(total_students=Count('studentid'))

    for s in student_queryset:
        student_labels.append(s['categoryid__categoryname'])
        student_data.append(s['total_students'])

    # Data for Sponsor Payments
    sponsor_labels = []
    sponsor_data = []

    sponsor_queryset = Tbl_payment.objects.values('requestid__sponsorid__sponsorname')\
        .annotate(total_amount=Sum('payamount'))\
        .order_by('-total_amount')  # Sort by highest payments

    for sponsor in sponsor_queryset:
        sponsor_labels.append(sponsor['requestid__sponsorid__sponsorname'])
        sponsor_data.append(sponsor['total_amount'])

    # Data for College Payments
    college_labels = []
    college_data = []

    college_queryset = (
        Tbl_payment.objects.values("requestid__postid__collegeid__collegename")
        .annotate(total_amount=Sum("payamount"))
        .order_by("-total_amount")  # Sort by highest payments
    )

    for college in college_queryset:
        college_labels.append(college["requestid__postid__collegeid__collegename"])
        college_data.append(college["total_amount"])

    # Data for Student Payment (Pie Chart)
    pay_labels = []
    pay_data = []
    
    pay_queryset = Tbl_student.objects.filter(status="Completed")\
        .values('collegeid__collegename')\
        .annotate(total_students=Count('studentid'))
    
    for s in pay_queryset:
        pay_labels.append(s['collegeid__collegename'])
        pay_data.append(s['total_students'])

    return render(request, "Admin/index.html", {
        'student_labels': student_labels,
        'student_data': student_data,
        'sponsor_labels': sponsor_labels,
        'sponsor_data': sponsor_data,
        'college_labels': college_labels,
        'college_data': college_data,
        'pay_labels': pay_labels,
        'pay_data': pay_data,
    })



def district(request):
    return render(request,'Admin/district.html')
def district_process(request):
    if request.method == "POST":
        dname=request.POST.get("districtname") #TEXTBOXNAME
        dob= Tbl_district()
        dob.districtname= dname #cob.categoryname=filedname in table
        if Tbl_district.objects.filter(districtname=dname).exists():
            return HttpResponse("<script>alert('Already Exists...');window.location='/admin/district';</script>")
        else:
            dob.save()
            return HttpResponse("<script>alert('succesfully inserted');window.location='/admin/district';</script>")
def viewdistrict(request):
    district = Tbl_district.objects.all()
    return render(request,'Admin/viewdistrict.html',{'district':district})
def deletedistrict(request, districtid):
    dob = Tbl_district.objects.get(districtid=districtid)
    dob.delete()
    return HttpResponse("<script>alert('succesfully Deleted');window.location='/admin/viewdistrict';</script>")


def editdistrict(request, districtid):
    if request.method == 'POST':
        districtname = request.POST.get("districtname")
        
        # Get the district object
        district = Tbl_district.objects.get(districtid=districtid)
        district.districtname = districtname
        district.save()
        
        return HttpResponse("<script>alert('Successfully Updated');window.location='/admin/viewdistrict';</script>")  

    # Fetch the district for editing
    district = Tbl_district.objects.get(districtid=districtid)
    
    return render(request, "Admin/editdistrict.html", {'district': district})  # Ensure only 'district' is passed

def editlocation(request, locationid):
    location =Tbl_location.objects.get(locationid=locationid)
    districts = Tbl_district.objects.all()

    if request.method == "POST":
        locationname = request.POST["locationname"].strip()

        if  not locationname:
            return render(request, "Admin/editlocation.html", {
                "location": location,
                "districts": districts,
                "error": "All fields are required!"
            })

        location.locationname = locationname
        location.save()
        return redirect("viewlocation")  # Redirect to location list page after updating

    return render(request, "Admin/editlocation.html", {"l": location, "districts": districts})

def location(request):
    districts = Tbl_district.objects.all()
    return render(request,'Admin/location.html',{'districts':districts})
def location_process(request):
    if request.method == "POST":
        districtid=request.POST.get("districtid")
        lname=request.POST.get("locationname") #TEXTBOXNAME
        lob= Tbl_location()
        lob.locationname= lname #cob.categoryname=filedname in table
        lob.districtid= Tbl_district.objects.get(districtid=districtid) 
        if Tbl_location.objects.filter(locationname=lname,districtid=districtid).exists():
            return HttpResponse("<script>alert('Already Exists...');window.location='/admin/location';</script>")
        else:
            lob.save()
            return HttpResponse("<script>alert('succesfully inserted');window.location='/admin/location';</script>")
def viewlocation(request):
    districts = Tbl_district.objects.all()
    return render(request,'Admin/viewlocation.html',{'districts':districts})
def deletelocation(request, locationid):
    lob = Tbl_location.objects.get(locationid=locationid)
    lob.delete()
    return HttpResponse("<script>alert('succesfully Deleted');window.location='/admin/viewlocation';</script>")
def filllocation(request):
    did = int(request.POST.get("did"))
    location = Tbl_location.objects.filter(districtid=did).values()
    return JsonResponse(list(location),safe=False)

    
def feecategory(request):
    return render(request,'Admin/feecategory.html')
def feecategory_process(request):
    if request.method == "POST":
        fname=request.POST.get("feecategoryname") #TEXTBOXNAME
        fob= Tbl_feecategory()
        fob.categoryname= fname 
        if Tbl_feecategory.objects.filter(categoryname=fname).exists():
            return HttpResponse("<script>alert('Already Exists...');window.location='/admin/feecategory';</script>")
        else:
            fob.save()
            return HttpResponse("<script>alert('succesfully inserted');window.location='/admin/feecategory';</script>")
def viewfeecategory(request):
    fee_category = Tbl_feecategory.objects.all()
    return render(request,'Admin/viewfeecategory.html',{'fee_category':fee_category})
def deletefeecategory(request, categoryid):
    fob = Tbl_feecategory.objects.get(categoryid=categoryid)
    fob.delete()
    return HttpResponse("<script>alert('succesfully Deleted');window.location='/admin/viewfeecategory';</script>")

def editfeecategory(request, categoryid):
    if request.method == 'POST':
        categoryname = request.POST.get("categoryname")
        
        # Get the district object
        category = Tbl_feecategory.objects.get(categoryid=categoryid)
        category.categoryname = categoryname
        category.save()
        
        return HttpResponse("<script>alert('Successfully Updated');window.location='/admin/viewfeecategory';</script>")  

    # Fetch the district for editing
    category = Tbl_feecategory.objects.get(categoryid=categoryid)
    
    return render(request, "Admin/editfeecategory.html", {'category': category})  # Ensure only 'district' is passed


    
def loginrequest(request):
    college = Tbl_college.objects.filter(loginid__status='not confirmed')
    return render(request,'Admin/loginrequest.html',{'college':college})
    


def confirmcollege(request, id):
    login = Tbl_login.objects.get(loginid=id)
    college = Tbl_college.objects.get(loginid=login)
    mailid = college.email
    login.status = 'confirmed'
    user_name = college.collegename
    login.save()

    # Create email message
    msg = EmailMessage()
    msg.set_content(
        f'Hai {user_name}, We are pleased to inform you that your college registration has been successfully approved. '
        'You can now log in using your registered username and password to access the system.\n\n'
        'If you have any questions or require further assistance, please feel free to contact us'
    )
    msg['Subject'] = "College Confirmation"
    msg['From'] = 'merlinvb19@gmail.com'
    msg['To'] = mailid 

   
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('merlinvb19@gmail.com', 'bxzutvrveubkmbpf')
        smtp.send_message(msg)

    return loginrequest(request)





def rejectcollege(request,id):
    login=Tbl_login.objects.get(loginid=id)
    college = Tbl_college.objects.get(loginid=login)
    mailid = college.email
    login.status='Rejected'
    user_name = college.collegename
    login.save()

    msg = EmailMessage()
    msg.set_content(
        f'Dear {user_name}, We regret to inform you that your college registration request has not been approved at this time. '
    'This decision may be due to incomplete information or not meeting the necessary criteria.\n\n'
    'If you believe this is an error or require further clarification, please feel free to contact us.'
    )
    msg['Subject'] = "College Confirmation"
    msg['From'] = 'merlinvb19@gmail.com'
    msg['To'] = mailid 

   
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('merlinvb19@gmail.com', 'bxzutvrveubkmbpf')
        smtp.send_message(msg)

    return loginrequest(request)

def loginsponsor(request):
    sponsor = Tbl_sponsor.objects.filter(loginid__status='not confirmed')
    return render(request,'Admin/loginsponsor.html',{'sponsor':sponsor})


    
def confirmsponsor(request,id):
    login = Tbl_login.objects.get(loginid=id)
    sponsor = Tbl_sponsor.objects.get(loginid=login)
    mailid = sponsor.email
    login.status='confirmed'
    user_name = sponsor.sponsorname
    login.save()
    msg = EmailMessage()
    msg.set_content(
        f'Dear {user_name},We are pleased to inform you that your sponsor registration has been successfully approved. '
    'You can now log in using your registered username and password to access the system and explore available sponsorship opportunities.\n\n'
    'If you have any questions or require further assistance, please feel free to contact us.\n\n'
    )
    msg['Subject'] = "College Confirmation"
    msg['From'] = 'merlinvb19@gmail.com'
    msg['To'] = mailid 

   
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('merlinvb19@gmail.com', 'bxzutvrveubkmbpf')
        smtp.send_message(msg)
    return loginsponsor(request)



def rejectsponsor(request,id):
    login=Tbl_login.objects.get(loginid=id)
    sponsor = Tbl_sponsor.objects.get(loginid=login)
    mailid = sponsor.email
    login.status='Rejected'
    user_name = sponsor.sponsorname
    login.save()
    msg = EmailMessage()
    msg.set_content(
        f'Dear {user_name},We regret to inform you that your sponsor registration request has not been approved at this time. '
    'This may be due to incomplete information or not meeting the necessary criteria.\n\n'
    'If you believe this is an error or require further clarification, please feel free to contact us.\n\n'
    )
    msg['Subject'] = "College Confirmation"
    msg['From'] = 'merlinvb19@gmail.com'
    msg['To'] = mailid 

   
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login('merlinvb19@gmail.com', 'bxzutvrveubkmbpf')
        smtp.send_message(msg)
    return loginsponsor(request)


def reportcategory(request):
    labels = []
    data = []

    queryset = Tbl_student.objects.values('categoryid__categoryname').annotate(total_students=Count('studentid'))
    for s in queryset:
        labels.append(s['categoryid__categoryname'])
        data.append(s['total_students'])

    return render(request, 'Admin/reportcategory.html', {  # Ensure spelling is correct
    'labels': labels,
    'data': data,
})



def reportsponsor(request):
    labels = []
    data = []

    # Aggregate the total amount paid by each sponsor
    queryset = Tbl_payment.objects.values('requestid__sponsorid__sponsorname')\
        .annotate(total_amount=Sum('payamount'))\
        .order_by('-total_amount')  # Sort by highest payments

    for sponsor in queryset:
        labels.append(sponsor['requestid__sponsorid__sponsorname'])
        data.append(sponsor['total_amount'])

    return render(request, 'Admin/reportsponsor.html', {  
        'labels': labels,
        'data': data,
    })


def reportcollege(request):
    labels = []
    data = []

    # Aggregate the total amount paid to each college
    queryset = (
        Tbl_payment.objects.values("requestid__postid__collegeid__collegename")
        .annotate(total_amount=Sum("payamount"))
        .order_by("-total_amount")  # Sort by highest payments
    )

    for college in queryset:
        labels.append(college["requestid__postid__collegeid__collegename"])
        data.append(college["total_amount"])

    return render(request, "Admin/reportcollege.html", {"labels": labels, "data": data})




class ExportExcelCollege(View):
    def get(self, request):
        location_id = request.GET.get('locationid')  # Get location ID from request

        response = HttpResponse(content_type='application/ms-excel')
        response['Content-Disposition'] = 'attachment; filename="college_list.xls"'

        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('Colleges')

        # Define the column headings
        row_num = 0
        columns = ['College Name', 'License No', 'Email', 'Student Count']
        for col_num, column_title in enumerate(columns):
            ws.write(row_num, col_num, column_title, xlwt.easyxf('font: bold 1'))

        # Fetch colleges only under the selected location
        queryset = Tbl_college.objects.filter(locationid=location_id).values_list('collegename', 'licenseno', 'email')
        
        for row in queryset:
            row_num += 1
            student_count = Tbl_student.objects.filter(collegeid__collegename=row[0]).count()
            row_data = list(row) + [student_count]  # Append student count to row data

            for col_num, cell_value in enumerate(row_data):
                ws.write(row_num, col_num, cell_value)

        wb.save(response)
        return response


def reportloccollege(request):
    districts = Tbl_district.objects.all()  # Fetch all districts
    return render(request, "Admin/reportloccollege.html", {"districts": districts})


def get_colleges_by_location(request):
    if request.method == "POST":
        location_id = request.POST.get("locationid")  # Get selected location ID
        colleges = Tbl_college.objects.filter(locationid=location_id)  # Fetch colleges under that location

        # Prepare college data with student count
        college_list = []
        for college in colleges:
            student_count = Tbl_student.objects.filter(collegeid=college).count()  # Count students in each college
            college_list.append({
                "collegename": college.collegename,
                "licenseno": college.licenseno,
                "email": college.email,
                "student_count": student_count
            })

        return JsonResponse(college_list, safe=False)

    return JsonResponse({"error": "Invalid request method"}, status=400)



def reportpaycount(request):
    labels = []
    data = []

    # Filter students with status "Completed" and count them per college
    queryset = Tbl_student.objects.filter(status="Completed").values('collegeid__collegename').annotate(total_students=Count('studentid'))

    for s in queryset:
        labels.append(s['collegeid__collegename'])
        data.append(s['total_students'])

    return render(request, 'Admin/reportpaycount.html', {  
        'labels': labels,
        'data': data,
    })


def logout(request):
    logid=request.session.get('loginId')
    if logid:
        request.session.clear()
        return redirect('/login')
    else:
        return HttpResponse("<script>alert('Authentication Required Login first');window.location='/login';</script>")








from django.utils.timezone import make_aware, get_current_timezone
from django.views import View
from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
import xlwt



class ExportProfitReport(View):
    def get(self, request):
        return render(request, 'admin/payment_report.html')

    def post(self, request):
        from_date_str = request.POST.get('fromDate')
        to_date_str = request.POST.get('toDate')

        if not from_date_str or not to_date_str:
            return HttpResponse("Both fromDate and toDate are required.")

        # Convert strings to timezone-aware datetime objects
        from_date = make_aware(datetime.strptime(from_date_str, '%Y-%m-%d'))
        to_date = make_aware(datetime.strptime(to_date_str, '%Y-%m-%d'))

        # Fetch payment data within the date range
        payments = Tbl_payment.objects.filter(paydate__range=(from_date, to_date)) \
            .select_related('requestid__sponsorid', 'requestid__postid') \
            .values(
                'requestid',
                'requestid__sponsorid__sponsorname',
                'requestid__postid__categoryid__categoryname',  # Assuming there's a post name field
                'payamount',
                'paydate'
            )

        # Generate Excel report if requested
        if 'export_excel' in request.POST:
            return self.export_to_excel(payments, from_date_str, to_date_str)

        context = {
            'from_date': from_date_str,
            'to_date': to_date_str,
            'report_data': payments
        }

        return render(request, 'admin/payment_report.html', context)

    def export_to_excel(self, payments, from_date, to_date):
        response = HttpResponse(content_type='application/vnd.ms-excel')
        filename = f"datewise_payment_report_{from_date}_to_{to_date}.xls"
        response['Content-Disposition'] = f'attachment; filename="{filename}"'

        wb = xlwt.Workbook(encoding='utf-8')
        ws = wb.add_sheet('Payment Report')

        # Define column headers
        columns = ['Request ID', 'Sponsor Name', 'Post Name', 'Total Amount', 'Payment Date']
        for col_num, column_title in enumerate(columns):
            ws.write(0, col_num, column_title, xlwt.easyxf("font: bold on"))

        # Write data rows
        for row_num, row_data in enumerate(payments, start=1):
            request_id = row_data['requestid']
            sponsor_name = row_data['requestid__sponsorid__sponsorname'] or "N/A"
            post_name = row_data.get('requestid__postid__categoryid__categoryname', "N/A")
            total_amount = row_data['payamount'] if row_data['payamount'] else 0
            payment_date = row_data['paydate'].strftime('%B %d, %Y, %I:%M %p')

            ws.write(row_num, 0, request_id)
            ws.write(row_num, 1, sponsor_name)
            ws.write(row_num, 2, post_name)
            ws.write(row_num, 3, f"₹{total_amount}")
            ws.write(row_num, 4, payment_date)

        wb.save(response)
        return response
