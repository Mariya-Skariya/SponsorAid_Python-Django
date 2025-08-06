from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.shortcuts import redirect,render
from Guestapp.models import Tbl_login,Tbl_college
from Adminapp.models import Tbl_district,Tbl_location
from Collegeapp.models import Tbl_post,Tbl_feecategoryamount
from Sponsorapp.models import Tbl_sponsor,Tbl_postrequest


def login(request):
    return render(request,'Guest/login.html')
from django.shortcuts import redirect


def login_process(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        logindata = Tbl_login.objects.filter(username=username).first()

        if logindata:
            if logindata.password == password:
                request.session['loginId'] = logindata.loginid  
                role = logindata.role.strip().lower() 
                status = logindata.status.strip().lower() 

                if role == "admin":
                    return redirect('adminhome')  # Change this line to redirect to adminhome

                elif role == "college":
                    if status == "confirmed":
                        return redirect('collegeindex')  # Change this line to redirect to collegehome
                    else:
                        return render(request, 'Guest/login.html', {"error": "Please wait for confirmation."})

                elif role == "sponsor":
                    if status == "confirmed":
                        sponsor = Tbl_sponsor.objects.filter(loginid=logindata).first()
                        
                        if sponsor:
                            postrequest = Tbl_postrequest.objects.filter(sponsorid=sponsor).first()

                            if postrequest:
                                request.session['sponsorid'] = sponsor.sponsorid
                                request.session['postid'] = postrequest.postid.postid if postrequest.postid else None

                                if postrequest.status.strip().lower() == "view":
                                    return redirect('sponsorposts')

                        return redirect('sponsorindex')   

                    else:
                        return render(request, 'Guest/login.html', {"error": "Please wait for confirmation."}) 
            else:
                return render(request, "Guest/login.html", {"error": "Incorrect password."})  

        return render(request, "Guest/login.html", {"error": "Incorrect username."})  

    return render(request, "Guest/login.html")



def guestindex(request):
    return render(request,'Guest/index.html')


def collegereg(request):
    district = Tbl_district.objects.all()
    return render(request, 'Guest/collegereg.html',{'district': district})

    
def collegereg_process(request):
    if request.method == 'POST':
        lob=Tbl_login()
        lob.username=request.POST.get("username")
        lob.password=request.POST.get("password")
        lob.role="College"
        lob.status="not confirmed"
        if Tbl_login.objects.filter(username=request.POST.get("username")).exists():
            return HttpResponse("<script>alert('Already Exists..');window.location='/guestapp/collegereg';</script>")
        else:
            lob.save()
            cob=Tbl_college()
            cob.collegename=request.POST.get("collegename")
            cob.email = request.POST.get("email")
            cob.contact=request.POST.get("contact")
            cob.address=request.POST.get("address")
            cob.licenseno = request.POST.get("liscenseno")
            cob.photo=request.FILES["photo"]
            cob.locationid=Tbl_location.objects.get(locationid=request.POST.get("location"))
            cob.loginid=lob
            cob.save()
            return HttpResponse("<script>alert('Successfully registered');window.location='/collegereg';</script>")


        
def viewpostss(request):
    district = Tbl_district.objects.all()
    return render(request, 'Guest/viewpost.html',{'district': district})

def get_colleges(request):
    if request.method == "POST":
        locationid = request.POST.get('locationid')  
        
        if locationid:
            colleges = Tbl_college.objects.filter(locationid=locationid,loginid__status="confirmed").values('collegeid',
                'photo', 'collegename', 'address', 'contact', 'email'
            )
            return JsonResponse({'colleges': list(colleges)}, safe=False)
    
    return JsonResponse({'colleges': []}, safe=False)

def viewmore(request, collegeid):
    college = Tbl_college.objects.get(collegeid=collegeid)  
    posts = Tbl_post.objects.filter(collegeid=college,status="Available").select_related('categoryid', 'collegeid', 'courseid')
    
    post_list = []
    for post in posts:
        if post.categoryid_id == 1:  
            fee_category_amount = Tbl_feecategoryamount.objects.filter(
                categoryid=post.categoryid, collegeid=post.collegeid, courseid=post.courseid
            ).first()
            coursename = post.courseid.coursename if post.courseid else "N/A"  
        else: 
            fee_category_amount = Tbl_feecategoryamount.objects.filter(
                categoryid=post.categoryid, collegeid=post.collegeid, courseid__isnull=True
            ).first()
            coursename = None  

        post_data = {
            'postid': post.postid,  
            'photo': post.photo,
            'categoryname': post.categoryid.categoryname,
            'postdescription': post.postdescription,
            'studentcount': post.studentcount,
            'amount': fee_category_amount.amount if fee_category_amount else "N/A",
        }

        if coursename: 
            post_data['coursename'] = coursename

        post_list.append(post_data)

    return render(request, 'Guest/viewmore.html', {'college': college, 'post_list': post_list})


def sponsorreg(request):
    district = Tbl_district.objects.all()
    return render(request, 'Guest/sponsorreg.html', {'district': district})

def sponsorreg1(request, postid):
    request.session['postid']=postid
    district = Tbl_district.objects.all()
    return render(request, 'Guest/sponsorreg.html', {'district': district})


def sponsorreg_process(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        sponsorname = request.POST.get("sponsorname")
        email = request.POST.get("email")
        contact = request.POST.get("contact")
        address = request.POST.get("address")
        locationid = request.POST.get("location")
        photo=request.FILES["photo"]

        if Tbl_login.objects.filter(username=username).exists():
            return HttpResponse("<script>alert('Already Exists..');window.location='/guestapp/sponsorreg';</script>")

        lob = Tbl_login(username=username, password=password, role="Sponsor", status="not confirmed")
        lob.save()

        
        sob = Tbl_sponsor(
            sponsorname=sponsorname,
            email=email,
            contact=contact,
            address=address,
            locationid=Tbl_location.objects.get(locationid=locationid),
            loginid=lob,
            photo=photo,
        )
        sob.save()
        
        # postid = request.session.get('postid') 
        # if postid:
        #     post = Tbl_post.objects.get(postid=postid)  
        #     post_request = Tbl_postrequest(
        #         postid=post,
        #         sponsorid=sob,   
        #         status="view"  
        #     )
        #     post_request.save()
        
        # request.session.pop('postid', None)
        # request.session.modified = True 

        return HttpResponse("<script>alert('Successfully registered');window.location='/login';</script>")


def changepassword(request):
    if request.method == 'POST':
        uname = request.POST.get("username")
        password = request.POST.get("password")
        newpwd = request.POST.get("newpwd")
        connewpwd = request.POST.get("connewpwd")

        if Tbl_login.objects.filter(username=uname, password=password).exists():
            lo = Tbl_login.objects.get(username=uname, password=password)
            if newpwd == connewpwd:
                lo.password = newpwd
                lo.save()
                return HttpResponse(
                    "<script>alert('Successfully updated!!');window.location='/'</script>")
            else:
                return HttpResponse(
                    "<script>alert('Password Mismatch !!');window.location='/changepassword'</script>")
        else:
            return HttpResponse(
                "<script>alert('Invalid Username or Password!!');window.location='/changepassword'</script>")

    return render(request, "Guest/changepassword.html")