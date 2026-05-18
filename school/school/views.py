from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth import authenticate,login as auth_login,logout
from app.EmailBackEnd import EmailBackend
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from app.models import CustomUser,Contact

def base(request):
    return render(request,'base.html')

def index(request):
    return render(request,'front/index.html')

def about(request):
    return render(request,'front/about.html')

def events(request):
    return render(request,'front/event.html')

def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        mobile=request.POST.get('mobile')
        message=request.POST.get('message')

        contact =Contact(
            name=name,
            email=email,
            mobile_no=mobile,
            message=message
        )
        contact.save()
        return redirect('contact')
    
    return render(request,'front/contact.html')

def login(request):
    return render(request,'login.html')

def dologin(request):
    if request.method=="POST":
        user=EmailBackend.authenticate(request,
                                       username=request.POST.get('email'),
                                       password=request.POST.get('password'),)
        if user is not None:
            auth_login(request,user)
            user_type=user.user_type
            if user_type=='1':
                return redirect('hod_home')
            elif user_type=='2':
                return redirect('staff_home')
            elif user_type=='3':
                return redirect('student_home')
            else:
                messages.error(request,'Email and password are invalid')
                return redirect('login')
        else:
            messages.error(request,'Email and password are invalid')
            return redirect('login')
    return redirect('login')
        
def dologout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='/')
def profile(request):
    user=CustomUser.objects.get(id=request.user.id )
    
    return render(request,'profile.html',{'user':user})

@login_required(login_url='/')
def profile_update(request):
    if request.method=="POST":
        profile_pic=request.FILES.get('profile_pic')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        # email=request.POST.get('email')
        # username=request.POST.get('username')
        password=request.POST.get('password')

        try:
            customuser=CustomUser.objects.get(id=request.user.id)
            customuser.first_name=first_name
            customuser.last_name=last_name
            if profile_pic != None and profile_pic != "":
                customuser.profile_pic=profile_pic
            if password != None and password != "":
                customuser.set_password(password)
            customuser.save()
            messages.success(request,'Your Profile Updates Successfully')
            return redirect('profile')
        except:
            messages.error(request,'failed to update profile')
            return redirect('profile')

    return render(request,'profile.html')