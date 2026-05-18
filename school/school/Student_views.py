from django.shortcuts import render,redirect
from django.contrib.auth.decorators import login_required
from app.models import Student,Notes,Assignment
from django.contrib import messages

@login_required(login_url='/')
def home(request):
    std = Student.objects.get(admin=request.user.id)
    context ={
        'std':std
    }
    return render(request,'student/home.html',context)

@login_required(login_url='/')
def view_note(request):
    std = Student.objects.get(admin=request.user.id)
    notes = Notes.objects.filter(course = std.course_id)
    return render(request,'student/view_notes.html',{'notes':notes})

@login_required(login_url='/')
def view_assignments(request):
    std = Student.objects.get(admin=request.user.id)
    assignment = Assignment.objects.filter(course = std.course_id)
    return render(request,'student/view_assignment.html',{'assignment':assignment})

