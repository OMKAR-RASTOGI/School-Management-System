from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from app.models import ClassRoom,Staff,Subject,Notes,Assignment
from django.contrib import messages


@login_required(login_url='/')
def home(request):
    staff =  Staff.objects.get(admin=request.user.id)
    subject = Subject.objects.filter(staff_id = staff)

    context = {
        'staff':staff,
        'subject':subject
    }
    return render(request,'staff/home.html',context)

@login_required(login_url='/')
def add_notes(request):
    staff =Staff.objects.get(admin = request.user.id)
    
    subject = Subject.objects.filter(staff_id = staff)
    course = ClassRoom.objects.all()
    context = {
        'course': course,
        'subject': subject,
    }
    if request.method == "POST":
        
        title=request.POST.get('title')
        course_id=request.POST.get('course_id')
        subject_id=request.POST.get('subject_id')
        notes_file=request.FILES.get('notes_file')

        course=ClassRoom.objects.get(id=course_id)
        subject=Subject.objects.get(id=subject_id)
        notes = Notes(
            title = title,
            course=course,
            subject = subject,
            notes_file =notes_file
        )
        notes.save()
        messages.success(request,'Notes are successfully Uploaded')
        return redirect('add_notes')
    return render(request,'staff/add_notes.html',context)

@login_required(login_url='/')
def view_notes(request):
    notes = Notes.objects.all()
    return render(request,'staff/view_notes.html',{'notes':notes})

@login_required(login_url='/')
def edit_notes(request,id):
    notes = Notes.objects.get(id=id)
    staff =Staff.objects.get(admin = request.user.id)
    course = ClassRoom.objects.all()
    subject = Subject.objects.filter(staff_id = staff)

    context = {
        'course':course,
        'subject':subject,
        'notes':notes,
    }
    return render(request,'staff/edit_notes.html',context)

@login_required(login_url='/')
def update_notes(request):

    if request.method == "POST":
        
        notes_id=request.POST.get('notes_id')
        title=request.POST.get('title')
        course_id=request.POST.get('course_id')
        subject_id=request.POST.get('subject_id')
        notes_file=request.FILES.get('notes_file')

        course=ClassRoom.objects.get(id=course_id)
        subject=Subject.objects.get(id=subject_id)

        notes = Notes.objects.get(id=notes_id)
        notes.title =title
        notes.course = course
        notes.subject = subject
        notes.notes_file = notes_file

        notes.save()
        messages.success(request,'Notes are successfully Updated')
        return redirect('view_notes')
    return render(request,'staff/edit_notes.html')


@login_required(login_url='/')
def delete_notes(request,id):
    notes = Notes.objects.get(id=id)
    notes.delete()
    messages.success(request,'Notes are successfully deleted')
    return redirect('view_notes')


@login_required(login_url='/')
def add_assignment(request):
    staff =Staff.objects.get(admin = request.user.id)
    subject = Subject.objects.filter(staff_id = staff)
    course = ClassRoom.objects.all()
    context = {
        'course': course,
        'subject': subject,
    }
    if request.method == "POST":
        
        title=request.POST.get('title')
        course_id=request.POST.get('course_id')
        subject_id=request.POST.get('subject_id')
        notes_file=request.FILES.get('notes_file')

        course=ClassRoom.objects.get(id=course_id)
        subject=Subject.objects.get(id=subject_id)
        assignment = Assignment(
            title = title,
            course=course,
            subject = subject,
            notes_file =notes_file
        )
        assignment.save()
        messages.success(request,'Assignment are successfully Uploaded')
        return redirect('add_assignment')
    return render(request,'staff/add_assignment.html',context)

@login_required(login_url='/')
def view_assignment(request):
    assignment = Assignment.objects.all()
    return render(request,'staff/view_assignment.html',{'assignment':assignment})

@login_required(login_url='/')
def edit_assignment(request,id):
    assignment = Assignment.objects.get(id=id)
    staff =Staff.objects.get(admin = request.user.id)
    course = ClassRoom.objects.all()
    subject = Subject.objects.filter(staff_id = staff)

    context = {
        'course':course,
        'subject':subject,
        'assignment':assignment,
    }
    return render(request,'staff/edit_assignment.html',context)

@login_required(login_url='/')
def update_assignment(request):

    if request.method == "POST":
        
        assign_id=request.POST.get('assign_id')
        title=request.POST.get('title')
        course_id=request.POST.get('course_id')
        subject_id=request.POST.get('subject_id')
        notes_file=request.FILES.get('notes_file')

        course=ClassRoom.objects.get(id=course_id)
        subject=Subject.objects.get(id=subject_id)

        assign = Assignment.objects.get(id=assign_id)
        assign.title =title
        assign.course = course
        assign.subject = subject
        assign.notes_file = notes_file

        assign.save()
        messages.success(request,'Assignment are successfully Updated')
        return redirect('view_assignment')
    return render(request,'staff/edit_assignment.html')

@login_required(login_url='/')
def delete_assignment(request,id):
    assign = Assignment.objects.get(id=id)
    assign.delete()
    messages.success(request,'Assignment are successfully deleted')
    return redirect('view_assignment')