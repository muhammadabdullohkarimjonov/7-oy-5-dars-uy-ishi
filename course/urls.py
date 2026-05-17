from django.urls import path

from .views import course_list, student_list, course_detail

urlpatterns = [
    path('', course_list, name='course_list'),

    path('students/', student_list, name='student_list'),

    path('course/<int:id>/', course_detail, name='course_detail'),
]
