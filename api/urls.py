from django.urls import path
from .views import patient_list,patient_detal,doctor_list,doctor_detal,PatientList,patientdetail
from rest_framework_simplejwt.views import (TokenObtainPairView,
    TokenRefreshView,)




urlpatterns = [
    path('login/', TokenObtainPairView.as_view(),name="accesstoken"),
    path('refresh/', TokenRefreshView.as_view(),name="refreshtoken"),

    path('patients/',patient_list),
    path('patients/<int:id>/',patient_detal),
    path('patient/',PatientList.as_view(),name="patientview"),
    path('patient/<int:pk>',patientdetail.as_view(),name="patientdetail"),
    path('doctors/',doctor_list),
    path('doctors/<int:id>/',doctor_detal)
    
]