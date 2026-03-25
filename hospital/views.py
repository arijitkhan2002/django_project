from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Doctor,Patient,Appointment


def home(request):
    return render(request,'index.html')


def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request,username=username,password=password)

        if user:
            login(request,user)
            return redirect('/')

    return render(request,'login.html')


def user_logout(request):
    logout(request)
    return redirect('/')


def doctor_signup(request):

    if request.method == "POST":

        first = request.POST['first']
        last = request.POST['last']
        username = request.POST['username']
        password = request.POST['password']

        department = request.POST['department']
        experience = request.POST['experience']
        mobile = request.POST['mobile']

        user = User.objects.create_user(
        first_name=first,
        last_name=last,
        username=username,
        password=password
        )

        Doctor.objects.create(
        user=user,
        department=department,
        experience=experience,
        mobile=mobile
        )

        return redirect('/login/')

    return render(request,'doctor_signup.html')


def patient_signup(request):

    if request.method == "POST":

        first = request.POST['first']
        last = request.POST['last']
        username = request.POST['username']
        password = request.POST['password']

        age = request.POST['age']
        gender = request.POST['gender']
        disease = request.POST['disease']
        mobile = request.POST['mobile']

        user = User.objects.create_user(
        first_name=first,
        last_name=last,
        username=username,
        password=password
        )

        Patient.objects.create(
        user=user,
        age=age,
        gender=gender,
        disease=disease,
        mobile=mobile
        )

        return redirect('/login/')

    return render(request,'patient_signup.html')


@login_required
def appointment(request):

    doctors = Doctor.objects.all()

    if request.method == "POST":

        doctor_id = request.POST['doctor']
        date = request.POST['date']

        patient = Patient.objects.get(user=request.user)

        Appointment.objects.create(
        doctor_id=doctor_id,
        patient=patient,
        appointment_date=date,
        status="Pending"
        )

        return redirect('/')

    return render(request,'appointment.html',{'doctors':doctors})


def doctors(request):

    data = Doctor.objects.all()

    return render(request,'doctors.html',{'doctors':data})