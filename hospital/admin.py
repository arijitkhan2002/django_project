from django.contrib import admin
from .models import Doctor,Patient,Appointment


class DoctorAdmin(admin.ModelAdmin):
    list_display = ['id','user','department','experience','mobile']


class PatientAdmin(admin.ModelAdmin):
    list_display = ['id','user','age','gender','disease','mobile']


class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['id','doctor','patient','appointment_date','status']


admin.site.register(Doctor,DoctorAdmin)
admin.site.register(Patient,PatientAdmin)
admin.site.register(Appointment,AppointmentAdmin)
