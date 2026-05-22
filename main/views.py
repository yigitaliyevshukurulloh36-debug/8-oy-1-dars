from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import render, get_object_or_404, redirect

from .models import Course, Student
from .forms import CourseForm, StudentForm

def home(request):
    courses = Course.objects.all()
    students = Student.objects.all()
    context = {
        "courses": courses,
        "students": students,
    }
    return render(request, 'main/home.html', context)

def course_student(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    courses = Course.objects.all()
    students = course.students.all()
    context = {
        'courses': courses,
        'students': students,
        'course_name': course.name,
        'course': course,
    }
    return render(request, 'main/home.html', context)

@login_required(login_url='login')
@permission_required('main.view_student', raise_exception=True)
def student_detail(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    return render(request, 'main/student.html', {'student': student})


@login_required(login_url='login')
@permission_required('main.add_course', raise_exception=True)
def create_course(request):
    if request.method == 'POST':
        form = CourseForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            course = form.save()
            return redirect('course_student', course_id=course.pk)
    else:
        form = CourseForm()

    context = {
        'form': form,
        'title': "Yangi kurs qo'shish"
    }
    return render(request, 'main/create_course.html', context)


@login_required(login_url='login')
@permission_required('main.add_student', raise_exception=True)
def create_student(request):
    if request.method == 'POST':
        form = StudentForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            student = form.save()
            return redirect('student', student_id=student.pk)
    else:
        form = StudentForm()

    context = {
        'form': form,
        'title': "Yangi talaba qo'shish"
    }
    return render(request, 'main/create_student.html', context)


@login_required(login_url='login')
@permission_required('main.change_course', raise_exception=True)
def course_update(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if request.method == 'POST':
        form  = CourseForm(data=request.POST, files=request.FILES, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_student', course_id=course.pk)
    else:
        form = CourseForm(instance=course)
    context = {
        'form': form,
        'title': f"{course.name}ni o'zgartirish"
    }
    return render(request, 'main/create_course.html', context)


@login_required(login_url='login')
@permission_required('main.change_student', raise_exception=True)
def student_update(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    if request.method == 'POST':
        form = StudentForm(data=request.POST, files=request.FILES, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student', student_id=student.pk)
    else:
        form = StudentForm(instance=student)
    context = {
        'form': form,
        'title': f"{student.name}ni o'zgartirish",
    }
    return render(request, 'main/create_student.html', context)




