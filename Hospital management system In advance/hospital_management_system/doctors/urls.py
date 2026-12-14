from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('patients/', views.patients, name='patients'),
    path('appointments/', views.appointments, name='appointments'),
    path('appointments/<int:pk>/status/<str:status>/', views.appointment_status, name='appointment_status'),
    path('medical-records/', views.medical_records, name='medical_records'),
    path('prescriptions/', views.prescriptions, name='prescriptions'),
    path('profile/', views.profile, name='profile'),
]
