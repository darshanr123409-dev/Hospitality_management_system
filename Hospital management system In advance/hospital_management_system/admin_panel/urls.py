from django.urls import path
from . import views

app_name = "admin_panel"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    
    # Doctors CRUD
    path("doctors/", views.doctors, name="doctors"),
    path("doctors/add/", views.doctor_add, name="doctor_add"),
    path("doctors/<int:doctor_id>/delete/", views.doctor_delete, name="doctor_delete"),
    
    # Patients CRUD
    path("patients/", views.patients, name="patients"),
    path("patients/add/", views.patient_add, name="patient_add"),
    path("patients/<int:patient_id>/delete/", views.patient_delete, name="patient_delete"),
    
    # Appointments CRUD & Status
    path("appointments/", views.appointments, name="appointments"),
    path("appointments/book/", views.appointment_book, name="appointment_book"),
    path("appointments/<int:appointment_id>/status/<str:status>/", views.appointment_status, name="appointment_status"),
    
    # Admissions
    path("admissions/", views.admissions, name="admissions"),
    path("admissions/admit/", views.admit_patient, name="admit_patient"),
    path("admissions/<int:admission_id>/discharge/", views.discharge_patient, name="discharge_patient"),
    
    # Rooms
    path("rooms/", views.rooms, name="rooms"),
    path("rooms/add/", views.room_add, name="room_add"),
    
    # Billing
    path("billing/", views.billing, name="billing"),
    path("billing/add/", views.invoice_add, name="invoice_add"),
    
    # Pharmacy
    path("pharmacy/", views.pharmacy, name="pharmacy"),
    path("pharmacy/add/", views.medicine_add, name="medicine_add"),
    path("pharmacy/<int:medicine_id>/delete/", views.medicine_delete, name="medicine_delete"),
    
    # Reports & Statistics
    path("reports/", views.reports, name="reports"),
]
