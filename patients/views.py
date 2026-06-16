from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import patient
from .form import patientformModel

# Create your views here.
@login_required
def home(request):
   
    return render(request,'patients/home.html')

def loginUser(request):
    
    if request.user.is_authenticated:
        return redirect('home')

    if request.method=="POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request,username=username,password=password)
        if user is not None:  
            login(request,user)
            messages.success(request,"Login Sucessful") 
            return redirect("home")  
        else:
          messages.error(request,"User name and Password Invalid") 
          return  render(request,'patients/login.html')       
    
    return render(request,'patients/login.html')

def logoutuser(request):
    logout(request)
    return redirect('login')

@login_required
def about(request):
    # patients = patient.objects.filter(Q(dob__lt='2024-01-01') | Q(sex="female"))
    patients = patient.objects.all()
    if request.method =="POST":

         form = patientformModel(request.POST,request.FILES)
         if form.is_valid():
             form.save()
             return redirect('about')
    else:
        form = patientformModel()
     
    return render(request,'patients/about.html',{"patients":patients,'form':form})
@login_required
def  register(request):
   return render(request,'patients/register.html')

@login_required
def delpatient(request,id):
    dpatient = get_object_or_404(patient,id=id)
    dpatient.delete() 
    return redirect('about')
@login_required
def updatepatient(request,id=None):
    # patients = patient.objects.filter(Q(dob__lt='2024-01-01') | Q(sex="female"))
    patients = patient.objects.all()
    upatient = None
    if id :
        upatient = get_object_or_404(patient,id=id)
       
    if request.method =="POST":
         form = patientformModel(request.POST,request.FILES,instance=upatient)
         if form.is_valid():
             form.save()
             return redirect('about')
    
    else:
        form = patientformModel(instance=upatient)

    return render(request,'patients/about.html',{"patients":patients,'form':form})
        
    
