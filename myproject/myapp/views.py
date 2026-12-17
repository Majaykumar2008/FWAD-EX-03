from django.shortcuts import render, redirect, get_object_or_404
from .models import Student

def home(request):
    return render(request, 'home.html', {'students': Student.objects.all()})

def add(request):
    if request.method == 'POST':
        Student.objects.create(name=request.POST['name'], email=request.POST['email'])
    return redirect('home')

def update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.save()
    return redirect('home')

def delete(request, id):
    if request.method == 'POST':
        get_object_or_404(Student, id=id).delete()
    return redirect('home')
