from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from app.models import ClassRoom,Session_Year,CustomUser,Student,Staff,Subject,Contact
from django.contrib import messages

@login_required(login_url='/')
def home(request):
    student_count = Student.objects.all().count()
    staff_count = Staff.objects.all().count()
    course_count = ClassRoom.objects.all().count()
    subject_count = Subject.objects.all().count()

    student_male_count = Student.objects.filter(gender = 'Male').count()
    student_female_count = Student.objects.filter(gender = 'Female').count()

    context ={
         'student_count':student_count,
         'staff_count':staff_count,
         'course_count':course_count,
         'subject_count':subject_count,
         'student_male_count':student_male_count,
         'student_female_count':student_female_count
    }
    return render(request,'hod/home.html',context)

@login_required(login_url='/')
def add_student(request):
    course=ClassRoom.objects.all()
    session=Session_Year.objects.all()

    if request.method=="POST":
        profile_pic=request.FILES.get('profile_pic')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        DOB=request.POST.get('DOB')
        email=request.POST.get('email')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        username=request.POST.get('username')
        password=request.POST.get('password')
        course_id=request.POST.get('course_id')
        session_year_id=request.POST.get('session_year_id')

        if CustomUser.objects.filter(email=email).exists():
            messages.warning(request,'Email already exists')
            return redirect('add_student')
        if CustomUser.objects.filter(username=username).exists():
            messages.warning(request,'Username already exists')
            return redirect('add_student')
        else:
            user = CustomUser(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                profile_pic=profile_pic,
                user_type=3
            )

            user.set_password(password)
            user.save()

            course=ClassRoom.objects.get(id=course_id)
            session_year=Session_Year.objects.get(id=session_year_id)

            stud = Student(
                admin=user,
                address=address,
                session_year_id=session_year,
                course_id=course,
                gender=gender,
                DOB=DOB
                )
            stud.save()
            messages.success(request,user.first_name + " "+ user.last_name+' are successfully saved')
            return redirect('add_student')
    context={
        'course':course,
        'session':session
    }
    return render(request,'hod/add_student.html',context)

@login_required(login_url='/')
def view_student(request):
    student = Student.objects.all()

    context={
        'student':student,
    }
    return render(request,'hod/view_student.html',context)

@login_required(login_url='/')
def edit_student(request,id):
    student = Student.objects.filter(id=id)
    course=ClassRoom.objects.all()
    session=Session_Year.objects.all()
    context={
        'student':student,
        'course':course,
        'session':session
    }
    return render(request,'hod/edit_student.html',context)

@login_required(login_url='/')
def update_student(request):

    if request.method=="POST":
        profile_pic=request.FILES.get('profile_pic')
        student_id=request.POST.get('student_id')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        DOB=request.POST.get('DOB')
        email=request.POST.get('email')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        username=request.POST.get('username')
        password=request.POST.get('password')
        course_id=request.POST.get('course_id')
        session_year_id=request.POST.get('session_year_id')

        user = CustomUser.objects.get(id=student_id)
        user.first_name=first_name
        user.last_name=last_name
        user.email=email
        user.username=username

        if profile_pic != None and profile_pic != "":
                user.profile_pic=profile_pic
        if password != None and password != "":
                user.set_password(password)
        user.save()

        student=Student.objects.get(admin=student_id)
        student.address=address
        student.gender=gender
        student.DOB=DOB

        course=ClassRoom.objects.get(id=course_id)
        student.course_id=course

        session_year = Session_Year.objects.get(id=session_year_id)
        student.session_year_id=session_year

        student.save()
        messages.success(request,'Record are successfully updated')
        return redirect('view_student')


    return render(request,'hod/edit_student.html')

@login_required(login_url='/')
def delete_student(request,id):
    student = CustomUser.objects.get(id=id)
    student.delete()
    # messages.success(request,'Record are successfully deleted')
    return redirect('view_student')

@login_required(login_url='/')
def add_course(request):
    if request.method=="POST":
        course_name=request.POST.get('course_name')
        course = ClassRoom(
               name=course_name
          )
        course.save()
        messages.success(request,'Course are successfully added')

    return render(request,'hod/add_class.html')

@login_required(login_url='/')
def view_course(request):
     course = ClassRoom.objects.all()
     return render(request,'hod/view_class.html',{'course':course})

@login_required(login_url='/')
def edit_course(request,id):
     course = ClassRoom.objects.get(id=id)
     return render(request,'hod/edit_class.html',{'course':course})

@login_required(login_url='/')
def update_course(request):
     if request.method=="POST":
        course_name=request.POST.get('course_name')
        course_id=request.POST.get('course_id')

        course = ClassRoom.objects.get(id=course_id)
        course.name=course_name
        course.save()
        messages.success(request,'Course are successfully updated')
        return redirect('view_course')
     return render(request,'hod/edit_class.html',{'course':course})

@login_required(login_url='/')
def delete_course(request,id):
    course = ClassRoom.objects.get(id=id)
    course.delete()
    # messages.success(request,'Record are successfully deleted')
    return redirect('view_course')

@login_required(login_url='/')
def add_staff(request):
     if request.method=="POST":
        profile_pic=request.FILES.get('profile_pic')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        DOB=request.POST.get('DOB')
        email=request.POST.get('email')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        username=request.POST.get('username')
        password=request.POST.get('password')

        if CustomUser.objects.filter(email=email).exists():
            messages.warning(request,'Email already exists')
            return redirect('add_staff')
        if CustomUser.objects.filter(username=username).exists():
            messages.warning(request,'Username already exists')
            return redirect('add_staff')
        else:
            user = CustomUser(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                profile_pic=profile_pic,
                user_type=2
            )

            user.set_password(password)
            user.save()

            staff = Staff(
                admin=user,
                address=address,
                gender=gender,
                DOB=DOB
                )
            staff.save()
            messages.success(request,user.first_name + " "+ user.last_name+' are successfully saved')
            return redirect('add_staff')
     return render(request,'hod/add_staff.html')

@login_required(login_url='/')
def view_staff(request):
    staff= Staff.objects.all()
    return render(request,'hod/view_staff.html',{'staff':staff})

@login_required(login_url='/')
def edit_staff(request,id):
    staff= Staff.objects.get(id=id)
    return render(request,'hod/edit_staff.html',{'staff':staff})

@login_required(login_url='/')
def update_staff(request):
    if request.method=="POST":
        profile_pic=request.FILES.get('profile_pic')
        staff_id=request.POST.get('staff_id')
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        DOB=request.POST.get('DOB')
        email=request.POST.get('email')
        address=request.POST.get('address')
        gender=request.POST.get('gender')
        username=request.POST.get('username')
        password=request.POST.get('password')

        user = CustomUser.objects.get(id=staff_id)
        user.username=username
        user.first_name=first_name
        user.last_name=last_name
        user.email=email

        if profile_pic != None and profile_pic != "":
                user.profile_pic=profile_pic
        if password != None and password != "":
                user.set_password(password)

        user.save()

        staff = Staff.objects.get(admin=staff_id)
        staff.address=address
        staff.gender=gender
        staff.DOB=DOB
        staff.save()
        messages.success(request,'Staff updated successfully')
        return redirect('view_staff')

    return render(request,'hod/edit_staff.html')

@login_required(login_url='/')
def delete_staff(request,id):
    staff = CustomUser.objects.get(id=id)
    staff.delete()
    # messages.success(request,'Record are successfully deleted')
    return redirect('view_staff')

@login_required(login_url='/')
def add_subject(request):
     course = ClassRoom.objects.all()
     staff = Staff.objects.all()
     if request.method=="POST":
          subject_name=request.POST.get('subject_name')
          course_id=request.POST.get('course_id')
          staff_id=request.POST.get('staff_id')

          course = ClassRoom.objects.get(id=course_id)
          staff = Staff.objects.get(id=staff_id)

          subject = Subject(
               name=subject_name,
               course = course,
               staff = staff
          )
          subject.save()
          messages.success(request,'Subject are successfully added')
          return redirect('add_subject')
     context = {
          'staff':staff,
          'course':course
     }
     return render(request,'hod/add_subject.html',context)

@login_required(login_url='/')
def view_subject(request):
     subject = Subject.objects.all()
     return render(request,'hod/view_subject.html',{'subject':subject})

@login_required(login_url='/')
def edit_subject(request,id):
    subject= Subject.objects.get(id=id)
    course = ClassRoom.objects.all()
    staff = Staff.objects.all()
    context = {
         'subject':subject,
          'staff':staff,
          'course':course
     }
    return render(request,'hod/edit_subject.html',context)

def update_subject(request):
     if request.method=="POST":
          subject_id=request.POST.get('subject_id')
          subject_name=request.POST.get('subject_name')
          course_id=request.POST.get('course_id')
          staff_id=request.POST.get('staff_id')

          course = ClassRoom.objects.get(id=course_id)
          staff = Staff.objects.get(id=staff_id)

          subject = Subject(
               id= subject_id,
               name=subject_name,
               course = course,
               staff = staff
          )
          subject.save()
          messages.success(request,'Subject are successfully Updated')
          return redirect('view_subject')
     return render(request,'hod/edit_subject.html')

@login_required(login_url='/')
def delete_subject(request,id):
    subject= Subject.objects.get(id=id)
    subject.delete()
    messages.success(request,'Subject are successfully deleted')
    return redirect('view_subject')

@login_required(login_url='/')
def add_session(request):
     if request.method=="POST":
          session_year_start=request.POST.get('session_year_start')
          session_year_end=request.POST.get('session_year_end')
          session = Session_Year(
               session_start = session_year_start,
               session_end = session_year_end
          )
          session.save()
          messages.success(request,'Session are successfully added')
          return redirect('add_session')

     return render(request,'hod/add_session.html')

@login_required(login_url='/')
def view_session(request):
     session = Session_Year.objects.all()
     return render(request,'hod/view_session.html',{'session':session})

@login_required(login_url='/')
def edit_session(request,id):
    session = Session_Year.objects.filter(id=id)
    return render(request,'hod/edit_session.html',{'session':session})

@login_required(login_url='/')
def update_session(request):
     if request.method=="POST":
          session_id=request.POST.get('session_id')
          session_year_start=request.POST.get('session_year_start')
          session_year_end=request.POST.get('session_year_end')
          
          session = Session_Year(
               id=session_id,
               session_start = session_year_start,
               session_end = session_year_end
          )
          session.save()
          messages.success(request,'Session are successfully Updated')
          return redirect('view_session')

     return render(request,'hod/edit_session.html')

@login_required(login_url='/')
def delete_session(request,id):
    session = Session_Year.objects.get(id=id)
    session.delete()
    messages.success(request,'Session are successfully deleted')
    return redirect('view_session')

def view_query(request):
     query = Contact.objects.all()
     return render(request,'hod/view_query.html',{'query':query})