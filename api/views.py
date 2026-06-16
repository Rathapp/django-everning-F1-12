from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from patients.models import patient
from .serializers import PatientSerializer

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





        

