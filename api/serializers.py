from rest_framework import serializers
from patients.models import patient,doctor


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model=patient
        fields='__all__'

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model=doctor
        fields='__all__'