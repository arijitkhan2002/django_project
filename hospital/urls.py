from django.urls import path
from . import views
from . import views_api
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView

urlpatterns = [

# template urls
path('',views.home),
path('login/',views.user_login),
path('logout/',views.user_logout),

path('doctor-signup/',views.doctor_signup),
path('patient-signup/',views.patient_signup),

path('appointment/',views.appointment),
path('doctors/',views.doctors),

# api
path('api/doctors/',views_api.DoctorListAPI.as_view()),
path('api/patients/',views_api.PatientListAPI.as_view()),
path('api/appointments/',views_api.AppointmentListAPI.as_view()),

path('api/add-doctor/',views_api.add_doctor_api),
path('api/add-patient/',views_api.add_patient_api),
path('api/add-appointment/',views_api.add_appointment_api),

# jwt
path('api/token/',TokenObtainPairView.as_view()),
path('api/token/refresh/',TokenRefreshView.as_view()),

]
