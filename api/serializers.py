from rest_framework import serializers
from patients.models import patient


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model=patient
        fields='__all__'