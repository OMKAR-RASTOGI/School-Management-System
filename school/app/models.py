from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    USER=(
        (1,'HOD'),
        (2,'STAFF'),
        (3,'STUDENT'),
    )
    user_type=models.CharField(choices=USER,max_length=50,default=1)
    profile_pic=models.ImageField(upload_to='media/profile_pic')

class ClassRoom(models.Model):
    name=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name
    
class Session_Year(models.Model):
    session_start=models.CharField(max_length=100)
    session_end=models.CharField(max_length=100)

    def __str__(self) -> str:
        return self.session_start + " " + self.session_end


class Student(models.Model):
    admin = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    address=models.TextField()
    gender=models.CharField(max_length=100)
    DOB = models.CharField(max_length=20,default='-')
    course_id=models.ForeignKey(ClassRoom,on_delete=models.DO_NOTHING)
    session_year_id=models.ForeignKey(Session_Year,on_delete=models.DO_NOTHING)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self) -> str:   
        return self.admin.username
    

class Staff(models.Model):
    admin = models.OneToOneField(CustomUser,on_delete=models.CASCADE)
    address=models.TextField()
    gender=models.CharField(max_length=100)
    DOB = models.CharField(max_length=20,default='-')
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self) -> str:  
        return self.admin.username
    
class Subject(models.Model):
    name=models.CharField(max_length=100)
    course=models.ForeignKey(ClassRoom,on_delete=models.CASCADE)
    staff=models.ForeignKey(Staff,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.name
    
class Notes(models.Model):
    title=models.CharField(max_length=100)
    course=models.ForeignKey(ClassRoom,on_delete=models.CASCADE)
    subject=models.ForeignKey(Subject,on_delete=models.CASCADE)
    notes_file=models.ImageField(upload_to='media/notes_file')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.title
    
class Assignment(models.Model):
    title=models.CharField(max_length=100)
    course=models.ForeignKey(ClassRoom,on_delete=models.CASCADE)
    subject=models.ForeignKey(Subject,on_delete=models.CASCADE)
    notes_file=models.ImageField(upload_to='media/assign_file')
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return self.title
    
class Contact(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField()
    mobile_no=models.CharField(max_length=20)
    message=models.TextField()

    def __str__(self) -> str:
        return self.name