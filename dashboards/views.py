from django.shortcuts import render
from students.models import Student
from courses.models import Course
from lessons.models import Lessons

def student_dashboard(request):
    
    
