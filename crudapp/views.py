from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import Student
from .forms import StudentForm

# READ
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})

# CREATE
def student_create(request):
    form = StudentForm()
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request, 'student_form.html', {'form': form})

# UPDATE
def student_update(request, id):
    student = Student.objects.get(id=id)
    form = StudentForm(instance=student)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('/')
    return render(request, 'student_form.html', {'form': form})

# DELETE
def student_delete(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('/')