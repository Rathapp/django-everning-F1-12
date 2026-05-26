from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q
from .models import patient
from .form import patientformModel

# Create your views here.

def home(request):
   
    return render(request,'patients/home.html')

def about(request):
    # patients = patient.objects.filter(Q(dob__lt='2024-01-01') | Q(sex="female"))
    patients = patient.objects.all()

    if request.method =="POST":

         form = patientformModel(request.POST,request.FILES)
         if form.is_valid():
             form.save()
    else:
        form = patientformModel()
     
    
    return render(request,'patients/about.html',{"patients":patients,'form':form})

def  register(request):
   return render(request,'patients/register.html')