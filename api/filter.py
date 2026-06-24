import django_filters 
from  patients.models import patient

class patientFilter( django_filters.FilterSet ):
    # min_age = django_filters.NumberFilter(field_name=‘age',   	lookup_expr='gte’ )
    # max_age = django_filters.NumberFilter(field_name=‘age’,  	lookup_expr='lte'    )
    firstname = django_filters.CharFilter(field_name='first_name', 	lookup_expr='icontains')
    lastname = django_filters.CharFilter(field_name='last_name', 	lookup_expr='icontains')
    class Meta: 
        model = patient
        fields = ['first_name',
        'last_name',
        'sex',
        'is_active',]