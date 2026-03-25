from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Doctor,Patient,Appointment
from .serializers import DoctorSerializer,PatientSerializer,AppointmentSerializer


class DoctorListAPI(generics.ListAPIView):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    search_fields = ['department','mobile']
    ordering_fields = ['experience']


class PatientListAPI(generics.ListAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    search_fields = ['disease']
    ordering_fields = ['age']


class AppointmentListAPI(generics.ListAPIView):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer


@api_view(['POST'])
def add_doctor_api(request):

    serializer = DoctorSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)


@api_view(['POST'])
def add_patient_api(request):

    serializer = PatientSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)


@api_view(['POST'])
def add_appointment_api(request):

    serializer = AppointmentSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

    return Response(serializer.data)