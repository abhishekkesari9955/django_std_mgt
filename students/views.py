from django.shortcuts import render ,redirect
from .models import Student
# Create your views here.

def student_list(request):
    students =Student.objects.all()
    return render(request, 'students/students_list.html',
                  {'students':students})

print(hello)
def add_student(request):
    if request.method == 'POST':
        Student.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            age=request.POST['age'],
            course=request.POST['course']
        )
        return redirect('student_list')
    return render(request, 'students/add_student.html')
def edit_student(request, student_id):
    student = Student.objects.get(id=student_id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.save()
        return redirect('student_list')
    return render(request, 'students/edit_student.html', {'student': student})

def delete_student(request, student_id):
    student = Student.objects.get(id=student_id)
    student.delete()
    return redirect('student_list')