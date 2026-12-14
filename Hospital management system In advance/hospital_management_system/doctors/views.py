import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment
from medical_records.models import MedicalRecord
from prescriptions.models import Prescription
from accounts.decorators import role_required

@role_required('DOCTOR')
def get_current_doctor(request):
    if request.user.is_authenticated and hasattr(request.user, 'doctor_profile'):
        return request.user.doctor_profile
    return None

@role_required('DOCTOR')
def dashboard(request):
    doc = get_current_doctor(request)
    today = datetime.date.today()
    
    today_appts = Appointment.objects.filter(doctor=doc, appointment_date=today) if doc else []
    pending_count = Appointment.objects.filter(doctor=doc, status='Pending').count() if doc else 0
    my_patients_count = Patient.objects.filter(assigned_doctor=doc).count() if doc else Patient.objects.count()
    records_count = MedicalRecord.objects.filter(doctor=doc).count() if doc else MedicalRecord.objects.count()
    
    schedule = Appointment.objects.filter(doctor=doc).select_related('patient')[:6] if doc else []
    
    context = {
        'active': 'dashboard',
        'doctor': doc,
        'today_appointments_count': len(today_appts),
        'pending_count': pending_count,
        'my_patients_count': my_patients_count,
        'records_count': records_count,
        'schedule': schedule,
    }
    return render(request, 'doctors/dashboard.html', context)

@role_required('DOCTOR')
def patients(request):
    doc = get_current_doctor(request)
    if doc and Patient.objects.filter(assigned_doctor=doc).exists():
        patient_list = Patient.objects.filter(assigned_doctor=doc)
    else:
        patient_list = Patient.objects.all()
        
    return render(request, 'doctors/patients.html', {'active': 'patients', 'patients': patient_list, 'doctor': doc})

@role_required('DOCTOR')
def appointments(request):
    doc = get_current_doctor(request)
    appts = Appointment.objects.filter(doctor=doc).select_related('patient') if doc else Appointment.objects.all()
    return render(request, 'doctors/appointments.html', {'active': 'appointments', 'appointments': appts, 'doctor': doc})

@role_required('DOCTOR')
def appointment_status(request, pk, status):
    appt = get_object_or_404(Appointment, pk=pk)
    if status in ['Confirmed', 'Cancelled', 'Completed']:
        appt.status = status
        appt.save()
        messages.success(request, f"Appointment #{appt.id} marked as {status}.")
    return redirect('doctors:appointments')

@role_required('DOCTOR')
def medical_records(request):
    doc = get_current_doctor(request)
    records = MedicalRecord.objects.filter(doctor=doc).select_related('patient') if doc else MedicalRecord.objects.all()
    all_patients = Patient.objects.all()
    return render(request, 'doctors/medical_records.html', {'active': 'records', 'records': records, 'patients': all_patients, 'doctor': doc})

@role_required('DOCTOR')
def prescriptions(request):
    doc = get_current_doctor(request)
    rx_list = Prescription.objects.filter(doctor=doc).select_related('patient') if doc else Prescription.objects.all()
    all_patients = Patient.objects.all()
    return render(request, 'doctors/prescriptions.html', {'active': 'prescriptions', 'prescriptions': rx_list, 'patients': all_patients, 'doctor': doc})

@role_required('DOCTOR')
def profile(request):
    doc = get_current_doctor(request)
    if request.method == 'POST' and doc:
        doc.name = request.POST.get('name', doc.name).strip() or doc.name
        doc.specialty = request.POST.get('specialty', doc.specialty).strip() or doc.specialty
        doc.department = request.POST.get('department', doc.department).strip() or doc.department
        experience = request.POST.get('experience_years', doc.experience_years)
        doc.experience_years = int(experience) if str(experience).isdigit() else doc.experience_years
        doc.phone = request.POST.get('phone', doc.phone)
        doc.email = request.POST.get('email', doc.email)
        doc.qualification = request.POST.get('qualification', doc.qualification)
        doc.room_number = request.POST.get('room_number', doc.room_number)
        doc.consultation_fee = request.POST.get('consultation_fee', doc.consultation_fee)
        doc.bio = request.POST.get('bio', doc.bio)
        doc.save()
        request.user.first_name = doc.name.replace('Dr.', '').strip().split(' ', 1)[0]
        request.user.last_name = doc.name.replace('Dr.', '').strip().split(' ', 1)[1] if ' ' in doc.name.replace('Dr.', '').strip() else ''
        request.user.email = doc.email
        request.user.mobile = doc.phone
        request.user.save(update_fields=['first_name', 'last_name', 'email', 'mobile'])
        messages.success(request, "Doctor profile updated successfully!")
        return redirect('doctors:profile')
    return render(request, 'doctors/profile.html', {'active': 'profile', 'doctor': doc})
