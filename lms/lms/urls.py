"""
URL configuration for lms project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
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

from portal.views import *
from portal import views
urlpatterns = [
    path('admin/', admin.site.urls),

    path('',views.home_pg,name='home_pg'),

    path('register/',views.register,name='register'),


    path('submit_assignment/<int:c_id>/<int:a_id>/', views.submit_assignment, name='submit_assignment'),

    path('home_pg',views.home_pg,name='home_pg'),
    path('view_assignment/<int:c_id>/',views.view_assignment,name='view_assignment'),
    path('upload_assignment/<int:c_id>/',views.upload_assignment,name='upload_assignment'),
    path('notification',views.notification,name='notification'),
    path('view_material/<int:c_id>/', views.view_material, name='view_material'),
    path('upload_material/<int:course_id>/', views.upload_material, name='upload_material'),
    path('student/attendance/<int:course_id>/', views.view_attendance, name='view_attendance'),
    path('instructor/attendance/student/<int:student_id>/', views.mark_attendance, name='mark_attendance'),
    path('student/my-courses/', views.my_courses, name='my_courses'),

    path('instructor/course/<int:id>/students/', views.students_enrolled, name='students_enrolled'),
    path('log', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Student URLs
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('enroll/<int:id>/', views.enroll, name='enroll'),

    # Instructor URLs
    path('instructor/dashboard/', views.instructor_dashboard, name='instructor_dashboard'),
    path('instructor/add-course/', views.add_course, name='add_course'),
    path('instructor/update-course/<int:id>/', views.update_course, name='update_course'),
    
]
