from django.shortcuts import render
from .models import Course, Student

from django.shortcuts import render
from .models import Course, Student


def course_detail(request, id):
    course = Course.objects.get(id=id)

    context = {
        'course': course,
        'students': course.students.all()
    }

    return render(request, 'course/course_detail.html', context)

def course_list(request):
    courses = Course.objects.all()
    context = {
        'courses': courses
    }
    return render(request, 'course/all_course_list.html', context)

def student_list(request):
    students = Student.objects.all()
    context = {
        'students': students
    }
    return render(request, 'course/students_list.html', context)

