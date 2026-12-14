import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment
from medical_records.models import MedicalRecord
from billing.models import Invoice
from prescriptions.models import Prescription
from accounts.decorators import role_required

def get_current_patient(request):
    if request.user.is_authenticated and hasattr(request.user, 'patient_profile'):
        return request.user.patient_profile
    return None

@role_required('PATIENT')
def dashboard(request):
    pat = get_current_patient(request)
    next_appt = Appointment.objects.filter(patient=pat, status='Confirmed').order_by('appointment_date').first() if pat else None
    
    appts_count = Appointment.objects.filter(patient=pat).count() if pat else 0
    records_count = MedicalRecord.objects.filter(patient=pat).count() if pat else 0
    prescriptions_count = Prescription.objects.filter(patient=pat).count() if pat else 0
    invoices_count = Invoice.objects.filter(patient=pat).count() if pat else 0
    
    context = {
        'active': 'dashboard',
        'patient': pat,
        'next_appointment': next_appt,
        'appts_count': appts_count,
        'records_count': records_count,
        'prescriptions_count': prescriptions_count,
        'invoices_count': invoices_count,
    }
    return render(request, 'patients/dashboard.html', context)

def doctors(request):
    doc_list = Doctor.objects.filter(status='Active')
    slots = ['09:00 AM', '10:30 AM', '02:00 PM', '04:30 PM']
    return render(request, 'patients/doctors.html', {'active': 'doctors', 'doctors': doc_list, 'available_slots': slots})

@role_required('PATIENT')
def book_appointment(request):
    pat = get_current_patient(request)
    all_doctors = Doctor.objects.filter(status='Active')
    
    if request.method == 'POST':
        doctor_id = request.POST.get('doctor_id')
        date_str = request.POST.get('appointment_date')
        time_str = request.POST.get('appointment_time', '10:00 AM')
        appt_type = request.POST.get('appointment_type', 'General Consultation')
        symptoms = request.POST.get('symptoms', '').strip()
        patient_name = request.POST.get('patient_name', '').strip()
        
        doctor = get_object_or_404(Doctor, id=doctor_id)
        
        if pat and date_str and patient_name.casefold() == pat.name.casefold():
            Appointment.objects.create(
                patient=pat,
                doctor=doctor,
                appointment_date=date_str,
                appointment_time=time_str,
                appointment_type=appt_type,
                symptoms=symptoms,
                status='Pending'
            )
            messages.success(request, f"Your appointment request with {doctor.name} for {date_str} at {time_str} has been submitted!")
            return redirect('patients:appointments')
        else:
            messages.error(request, "Enter your registered patient name and choose a doctor and date.")

    context = {
        'active': 'book',
        'doctors': all_doctors,
        'patient': pat,
        'today': datetime.date.today().strftime('%Y-%m-%d'),
    }
    return render(request, 'patients/book_appointment.html', context)

@role_required('PATIENT')
def appointments(request):
    pat = get_current_patient(request)
    my_appts = Appointment.objects.filter(patient=pat).select_related('doctor') if pat else []
    return render(request, 'patients/appointments.html', {'active': 'appointments', 'appointments': my_appts, 'patient': pat})

@role_required('PATIENT')
def appointment_cancel(request, pk):
    pat = get_current_patient(request)
    appt = get_object_or_404(Appointment, pk=pk)
    if pat and appt.patient == pat:
        appt.status = 'Cancelled'
        appt.save()
        messages.info(request, f"Appointment #{appt.id} has been cancelled.")
    return redirect('patients:appointments')

@role_required('PATIENT')
def medical_records(request):
    pat = get_current_patient(request)
    records = MedicalRecord.objects.filter(patient=pat).select_related('doctor') if pat else []
    return render(request, 'patients/medical_records.html', {'active': 'records', 'records': records, 'patient': pat})

@role_required('PATIENT')
def invoice(request):
    pat = get_current_patient(request)
    inv = Invoice.objects.filter(patient=pat).select_related('doctor').first() if pat else Invoice.objects.first()
    return render(request, 'patients/invoice.html', {'active': 'invoice', 'invoice': inv, 'patient': pat})

@role_required('PATIENT')
def profile(request):
    pat = get_current_patient(request)
    if request.method == 'POST' and pat:
        pat.name = request.POST.get('name', pat.name).strip() or pat.name
        age = request.POST.get('age', pat.age)
        pat.age = int(age) if str(age).isdigit() else pat.age
        pat.gender = request.POST.get('gender', pat.gender)
        pat.blood_group = request.POST.get('blood_group', pat.blood_group)
        pat.phone = request.POST.get('phone', pat.phone)
        pat.email = request.POST.get('email', pat.email)
        pat.address = request.POST.get('address', pat.address)
        pat.emergency_contact = request.POST.get('emergency_contact', pat.emergency_contact)
        pat.allergies = request.POST.get('allergies', pat.allergies)
        pat.save()
        request.user.first_name, _, request.user.last_name = pat.name.partition(' ')
        request.user.email = pat.email
        request.user.mobile = pat.phone
        request.user.save(update_fields=['first_name', 'last_name', 'email', 'mobile'])
        messages.success(request, "Your medical profile was successfully updated.")
        return redirect('patients:profile')
    return render(request, 'patients/profile.html', {'active': 'profile', 'patient': pat})
