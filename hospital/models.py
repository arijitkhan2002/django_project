from django.db import models
from django.contrib.auth.models import User


class Doctor(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    department = models.CharField(max_length=100)
    experience = models.IntegerField()
    mobile = models.CharField(max_length=15)

    def __str__(self):
        return self.user.first_name


class Patient(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    disease = models.CharField(max_length=200)
    mobile = models.CharField(max_length=15)

    def __str__(self):
        return self.user.first_name


class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor,on_delete=models.CASCADE)
    patient = models.ForeignKey(Patient,on_delete=models.CASCADE)
    appointment_date = models.DateField()
    status = models.CharField(max_length=20)

    def __str__(self):
        return str(self.doctor)