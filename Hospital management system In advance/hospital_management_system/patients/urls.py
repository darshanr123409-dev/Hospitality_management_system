from django.urls import path
from . import views

app_name = 'patients'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('doctors/', views.doctors, name='doctors'),
    path('book-appointment/', views.book_appointment, name='book_appointment'),
    path('appointments/', views.appointments, name='appointments'),
    path('appointments/<int:pk>/cancel/', views.appointment_cancel, name='appointment_cancel'),
    path('medical-records/', views.medical_records, name='medical_records'),
    path('invoice/', views.invoice, name='invoice'),
    path('profile/', views.profile, name='profile'),
]
