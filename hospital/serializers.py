from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Doctor,Patient,Appointment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id','first_name','last_name','username']


class DoctorSerializer(serializers.ModelSerializer):

    user = UserSerializer()

    class Meta:
        model = Doctor
        fields = ['id','user','department','experience','mobile']


class PatientSerializer(serializers.ModelSerializer):

    user = UserSerializer()

    class Meta:
        model = Patient
        fields = ['id','user','age','gender','disease','mobile']


class AppointmentSerializer(serializers.ModelSerializer):

    doctor = DoctorSerializer()
    patient = PatientSerializer()

    class Meta:
        model = Appointment
        fields = ['id','doctor','patient','appointment_date','status']