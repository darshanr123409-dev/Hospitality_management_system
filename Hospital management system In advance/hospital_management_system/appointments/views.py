from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Appointment
from patients.models import Patient
from doctors.models import Doctor
from accounts.decorators import role_required

@role_required('ADMIN', 'DOCTOR', 'PATIENT')
def index(request):
    if request.user.is_authenticated:
        if request.user.role == 'ADMIN':
            return redirect('admin_panel:appointments')
        elif request.user.role == 'DOCTOR':
            return redirect('doctors:appointments')
        else:
            return redirect('patients:appointments')
    
    appts = Appointment.objects.select_related('patient', 'doctor').all()[:20]
    return render(request, 'admin_panel/appointments.html', {'appointments': appts, 'active': 'appointments'})

@role_required('PATIENT')
def book(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        date_str = request.POST.get('appointment_date')
        time_str = request.POST.get('appointment_time', '10:00 AM')
        symptoms = request.POST.get('symptoms', '')
        
        patient = get_object_or_404(Patient, id=patient_id)
        doctor = get_object_or_404(Doctor, id=doctor_id)
        
        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=date_str,
            appointment_time=time_str,
            symptoms=symptoms,
            status='Pending'
        )
        messages.success(request, f"Appointment requested with {doctor.name}.")
    return redirect('appointments:index')

@role_required('ADMIN', 'DOCTOR', 'PATIENT')
def cancel(request, pk):
    appt = get_object_or_404(Appointment, pk=pk)
    if request.user.role == 'PATIENT' and (not hasattr(request.user, 'patient_profile') or appt.patient != request.user.patient_profile):
        return redirect('patients:appointments')
    appt.status = 'Cancelled'
    appt.save()
    messages.info(request, f"Appointment #{appt.id} cancelled.")
    referer = request.META.get('HTTP_REFERER')
    return redirect(referer or 'appointments:index')

@role_required('ADMIN', 'DOCTOR')
def confirm(request, pk):
    appt = get_object_or_404(Appointment, pk=pk)
    appt.status = 'Confirmed'
    appt.save()
    messages.success(request, f"Appointment #{appt.id} confirmed.")
    referer = request.META.get('HTTP_REFERER')
    return redirect(referer or 'appointments:index')
