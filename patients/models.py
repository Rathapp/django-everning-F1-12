from django.db import models

# Create your models here.
class patient(models.Model):
    first_name = models.CharField(max_length=100,null=True,blank=True)
    last_name = models.CharField(max_length=100,null=True,blank=True)
    sex = models.CharField(max_length=6,null=False,blank=False,choices={'male':'Male','female':'Female'})
    dob = models.DateField(null=False,blank=False)
    phone = models.CharField(max_length=10,null=True,blank=True)
    address = models.CharField(max_length=150,null=True,blank=True)
    picture = models.ImageField(upload_to="profile/",default="prifile/user.png")
    created = models.DateTimeField(auto_now_add=True)
    updated =models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    class Meta:
        db_table = "patients"
        ordering = ['-created']

class doctor(models.Model):
    first_name = models.CharField(max_length=100,null=False,blank=False)
    last_name = models.CharField(max_length=100,null=False,blank=False)
    sex = models.CharField(max_length=6,null=False,blank=False,choices={'male':'Male','female':'Female'})
    dob = models.DateField(null=False,blank=False)
    phone = models.CharField(max_length=10,null=False,blank=False)
    address = models.CharField(max_length=150,null=False,blank=False)
    is_active = models.BooleanField(default=True)
    created = models.DateTimeField(auto_now_add=True)
    updated =models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    class Meta:
        db_table = "doctor"
        ordering = ['-created']

class appointment(models.Model):
    patient = models.ForeignKey(patient,on_delete=models.CASCADE)
    doctor = models.ForeignKey(doctor,on_delete=models.CASCADE)
    reason = models.CharField(max_length=200,null=True,blank=True)
    date_appointment = models.DateTimeField(null=False,blank=False)
    created = models.DateTimeField(auto_now_add=True)
    updated =models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.patient} -> {self.doctor}"
    class Meta:
        db_table = "appointment"
        ordering = ['-created']

