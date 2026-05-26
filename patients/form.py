from django import forms
from .models import patient

class patientformModel(forms.ModelForm):
    class Meta:
        model = patient
        # fields =['first_name','last_name']
        fields = '__all__'
        widgets= {
            'first_name': forms.TextInput( attrs={ 'class': 'form-control' }),
            'last_name': forms.TextInput( attrs={ 'class': 'form-control' }),
            'sex': forms.Select( attrs={ 'class': 'form-control' }),
            'dob': forms.DateInput( attrs={ 'class': 'form-control', 'type':'date'}),
            'phone':forms.TextInput( attrs={ 'class': 'form-control' }),
            'address':forms.TextInput( attrs={ 'class': 'form-control' }),
            'picture': forms.FileInput( attrs={ 'class': 'form-control' }),
            # 'is_active':forms.( attrs={ 'class': 'form-control' }),

        }
