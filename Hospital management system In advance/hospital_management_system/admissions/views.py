from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
import datetime
from .models import Admission
from patients.models import Patient
from doctors.models import Doctor
from rooms.models import Room

def index(request):
    if request.user.is_authenticated and request.user.role == 'ADMIN':
        return redirect('admin_panel:admissions')
    adms = Admission.objects.select_related('patient', 'doctor', 'room').all()
    return render(request, 'admin_panel/admissions.html', {'admissions': adms, 'active': 'admissions'})

def admit(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        room_id = request.POST.get('room_id')
        bed_number = request.POST.get('bed_number', 'Bed 1')
        reason = request.POST.get('reason', '')
        
        patient = get_object_or_404(Patient, id=patient_id)
        doctor = get_object_or_404(Doctor, id=doctor_id)
        room = get_object_or_404(Room, id=room_id)
        
        Admission.objects.create(
            patient=patient,
            doctor=doctor,
            room=room,
            bed_number=bed_number,
            admission_date=datetime.date.today(),
            reason=reason,
            status='Admitted'
        )
        room.occupied_beds += 1
        room.update_occupancy()
        messages.success(request, f"Patient {patient.name} admitted successfully.")
    return redirect('admissions:index')

def discharge(request, pk):
    adm = get_object_or_404(Admission, pk=pk)
    adm.status = 'Discharged'
    adm.discharge_date = datetime.date.today()
    adm.save()
    if adm.room and adm.room.occupied_beds > 0:
        adm.room.occupied_beds -= 1
        adm.room.update_occupancy()
    messages.success(request, f"Patient {adm.patient.name} discharged.")
    return redirect('admissions:index')
