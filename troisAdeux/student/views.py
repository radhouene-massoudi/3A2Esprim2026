from django.shortcuts import render
from django.http import HttpResponse
from .models import Student
# Create your views here.
def showMsg(request):
    return HttpResponse('<h1>bonjour</h1>')
def getstudents(request):
    klass='3a2'
    students=Student.objects.all #select * from studnet
    return render(request,'students.html',{'t':klass,'st':students})
