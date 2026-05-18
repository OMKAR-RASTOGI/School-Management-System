"""
URL configuration for school project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import: from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views,HOD_views,Staff_views,Student_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('base/', views.base,name='base'),

    # fronted
    path('', views.index,name='index'),
    path('about/', views.about,name='about'),
    path('events/', views.events,name='events'),
    path('contact/', views.contact,name='contact'),

    # login path
    path('login/', views.login,name='login'),
    path('dologin/', views.dologin,name='dologin'),
    path('logout/', views.dologout,name='logout'),

    # profile path
    path('profile/', views.profile,name='profile'),
    path('profile/update', views.profile_update,name='profile_update'),

    # hod panel url
    path('hod/home/', HOD_views.home,name='hod_home'),
    
    path('hod/student/add', HOD_views.add_student,name='add_student'),
    path('hod/student/view', HOD_views.view_student,name='view_student'),
    path('hod/student/edit/<str:id>', HOD_views.edit_student,name='edit_student'),
    path('hod/student/update', HOD_views.update_student,name='update_student'),
    path('hod/student/delete/<str:id>', HOD_views.delete_student,name='delete_student'),

    path('hod/staff/add', HOD_views.add_staff,name='add_staff'),
    path('hod/staff/view', HOD_views.view_staff,name='view_staff'),
    path('hod/staff/edit/<str:id>', HOD_views.edit_staff,name='edit_staff'),
    path('hod/staff/update', HOD_views.update_staff,name='update_staff'),
    path('hod/staff/delete/<str:id>', HOD_views.delete_staff,name='delete_staff'),

    path('hod/course/add', HOD_views.add_course,name='add_course'),
    path('hod/course/view', HOD_views.view_course,name='view_course'),
    path('hod/course/edit/<str:id>', HOD_views.edit_course,name='edit_course'),
    path('hod/course/update', HOD_views.update_course,name='update_course'),
    path('hod/course/delete/<str:id>', HOD_views.delete_course,name='delete_course'),

    path('hod/subject/add', HOD_views.add_subject,name='add_subject'),
    path('hod/subject/view', HOD_views.view_subject,name='view_subject'),
    path('hod/subject/edit/<str:id>', HOD_views.edit_subject,name='edit_subject'),
    path('hod/subject/update', HOD_views.update_subject,name='update_subject'),
    path('hod/subject/delete/<str:id>', HOD_views.delete_subject,name='delete_subject'),

    path('hod/session/add', HOD_views.add_session,name='add_session'),
    path('hod/session/view', HOD_views.view_session,name='view_session'),
    path('hod/session/edit/<str:id>', HOD_views.edit_session,name='edit_session'),
    path('hod/session/update', HOD_views.update_session,name='update_session'),
    path('hod/session/delete/<str:id>', HOD_views.delete_session,name='delete_session'),

    path('hod/query/view', HOD_views.view_query,name='view_query'),

    # staff panel url
    path('staff/home/', Staff_views.home,name='staff_home'),

    path('staff/notes/add', Staff_views.add_notes,name='add_notes'),
    path('staff/notes/view', Staff_views.view_notes,name='view_notes'),
    path('staff/notes/edit/<str:id>', Staff_views.edit_notes,name='edit_notes'),
    path('staff/notes/update', Staff_views.update_notes,name='update_notes'),
    path('staff/notes/delete/<str:id>', Staff_views.delete_notes,name='delete_notes'),

    path('staff/assignment/add', Staff_views.add_assignment,name='add_assignment'),
    path('staff/assignment/view', Staff_views.view_assignment,name='view_assignment'),
    path('staff/assignment/edit/<str:id>', Staff_views.edit_assignment,name='edit_assignment'),
    path('staff/assignment/update', Staff_views.update_assignment,name='update_assignment'),
    path('staff/assignment/delete/<str:id>', Staff_views.delete_assignment,name='delete_assignment'),

    # student panel url
    path('student/home/', Student_views.home,name='student_home'),
    path('student/note/view', Student_views.view_note,name='view_note'),
    path('student/assignments/view', Student_views.view_assignments,name='view_assignments'),
    
]+ static(settings.MEDIA_URL,document_root=settings.MEDIA_ROOT)
