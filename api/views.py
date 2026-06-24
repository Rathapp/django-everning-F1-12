from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from patients.models import patient,doctor
from .serializers import PatientSerializer,DoctorSerializer
from rest_framework.generics import (ListCreateAPIView,RetrieveUpdateDestroyAPIView)
from rest_framework.permissions import (IsAuthenticated)
from django_filters.rest_framework import (  DjangoFilterBackend )
from .pagination import StandardPagination
from .filter import patientFilter
from rest_framework.filters import SearchFilter
from rest_framework.filters import  OrderingFilter 


# Create your views here.
@api_view(['GET','POST'])
def patient_list(request):
    if request.method == "GET":
        pp = patient.objects.all()
        serializer = PatientSerializer(pp,many=True)
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])   
def patient_detal(request,id):

    try :
        pp = patient.objects.get(id=id)
    except pp.DoesNotExist:
        return Response(
            {"error": "Patient not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = PatientSerializer(pp,many=False)
        return Response(serializer.data)
    
    if request.method == "PUT":
        serializer = PatientSerializer(pp,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    if request.method == "DELETE":
        pp.delete()
        return Response({"message":"Delete sucessful"},status=status.HTTP_200_OK)


@api_view(['GET','POST'])
def doctor_list(request):
    if request.method == "GET":
        pp = doctor.objects.all()
        serializer = DoctorSerializer(pp,many=True)
        return Response(serializer.data)
    
    elif request.method == "POST":
        serializer = DoctorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])   
def doctor_detal(request,id):

    try :
        pp = doctor.objects.get(id=id)
    except pp.DoesNotExist:
        return Response(
            {"error": "Doctor not found"},
            status=status.HTTP_404_NOT_FOUND
        )
    if request.method == "GET":
        serializer = DoctorSerializer(pp,many=False)
        return Response(serializer.data)
    
    if request.method == "PUT":
        serializer = DoctorSerializer(pp,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    if request.method == "DELETE":
        pp.delete()
        return Response({"message":"Delete sucessful"},status=status.HTTP_200_OK)

class PatientList(ListCreateAPIView):
    queryset = patient.objects.all()
    serializer_class = PatientSerializer

    pagination_class = StandardPagination

    filter_backends = [ DjangoFilterBackend,SearchFilter,OrderingFilter  ]

    search_fields = [
        'first_name',
        'last_name',
        'sex'
    ]

    ordering_fields = [
    'dob',
    'created',
    'first_name',
    'last_name'
    ]

    filterset_class = patientFilter
    permission_classes = [ IsAuthenticated ]





class patientdetail(RetrieveUpdateDestroyAPIView):
    queryset = patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [ IsAuthenticated ]







        




        

