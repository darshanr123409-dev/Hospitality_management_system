from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Prescription
from patients.models import Patient
from doctors.models import Doctor

def index(request):
    if request.user.is_authenticated:
        if request.user.role == 'DOCTOR':
            return redirect('doctors:prescriptions')
        elif request.user.role == 'PATIENT':
            return redirect('patients:dashboard')
    prescriptions = Prescription.objects.select_related('patient', 'doctor').all()
    return render(request, 'doctors/prescriptions.html', {'prescriptions': prescriptions, 'active': 'prescriptions'})

def create(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        medicine_name = request.POST.get('medicine_name', '')
        dosage = request.POST.get('dosage', '')
        duration = request.POST.get('duration', '')
        instructions = request.POST.get('instructions', '')
        
        patient = get_object_or_404(Patient, id=patient_id)
        doctor = get_object_or_404(Doctor, id=doctor_id)
        
        Prescription.objects.create(
            patient=patient,
            doctor=doctor,
            medicine_name=medicine_name,
            dosage=dosage,
            duration=duration,
            instructions=instructions
        )
        messages.success(request, f"Prescription for {patient.name} created.")
    return redirect('prescriptions:index')
