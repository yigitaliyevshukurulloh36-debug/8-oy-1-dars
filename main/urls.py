from django.urls import path
from .views import (home, course_student, student_detail,
                    create_course, create_student, course_update,
                    student_update)

urlpatterns = [
    path('', home, name='home'),
    path('course_student/<int:course_id>/', course_student, name='course_student'),
    path('student/<int:student_id>/', student_detail, name='student'),
    path('create/course/', create_course, name='create_course'),
    path('create/student/', create_student, name='create_student'),
    path('course/<int:course_id>/update/', course_update, name='course_update'),
    path('student/<int:student_id>/update/', student_update, name='student_update'),
]