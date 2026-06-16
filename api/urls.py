from django.urls import path
from .views import patient_list,patient_detal



urlpatterns = [
  
    path('patients/',patient_list),
    path('patients/<int:id>/',patient_detal)
    
]