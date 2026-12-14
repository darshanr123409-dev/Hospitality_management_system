from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import MedicalRecord
from patients.models import Patient
from doctors.models import Doctor

def index(request):
    if request.user.is_authenticated:
        if request.user.role == 'DOCTOR':
            return redirect('doctors:medical_records')
        elif request.user.role == 'PATIENT':
            return redirect('patients:medical_records')
    records = MedicalRecord.objects.select_related('patient', 'doctor').all()
    return render(request, 'doctors/medical_records.html', {'records': records, 'active': 'records'})

def add(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        diagnosis = request.POST.get('diagnosis', '')
        symptoms = request.POST.get('symptoms', '')
        notes = request.POST.get('notes', '')
        treatment = request.POST.get('treatment', '')
        
        patient = get_object_or_404(Patient, id=patient_id)
        doctor = Doctor.objects.filter(id=doctor_id).first()
        
        MedicalRecord.objects.create(
            patient=patient,
            doctor=doctor,
            diagnosis=diagnosis,
            symptoms=symptoms,
            doctor_notes=notes,
            treatment_plan=treatment
        )
        messages.success(request, f"Medical record added for {patient.name}.")
    return redirect('medical_records:index')
