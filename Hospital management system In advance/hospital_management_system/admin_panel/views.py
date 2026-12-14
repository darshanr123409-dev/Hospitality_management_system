import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Sum, Count
from django.http import JsonResponse
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment
from admissions.models import Admission
from rooms.models import Room
from billing.models import Invoice
from pharmacy.models import Medicine
from accounts.decorators import role_required

@role_required('ADMIN')
def dashboard(request):
    today = datetime.date.today()
    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.count()
    appointments_today = Appointment.objects.filter(appointment_date=today).count()
    
    paid_sum = Invoice.objects.filter(payment_status='Paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    recent_appointments = Appointment.objects.select_related('patient', 'doctor').all()[:6]
    
    all_doctors = Doctor.objects.filter(status='Active')
    all_patients = Patient.objects.all()
    available_rooms = Room.objects.filter(status='Available')
    
    context = {
        'active': 'dashboard',
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'appointments_today': appointments_today,
        'total_revenue': f"{paid_sum:,.0f}",
        'recent_appointments': recent_appointments,
        'doctors': all_doctors,
        'patients': all_patients,
        'available_rooms': available_rooms,
    }
    return render(request, 'admin_panel/dashboard.html', context)

@role_required('ADMIN')
def doctors(request):
    doc_list = Doctor.objects.all()
    departments = sorted(list(set(Doctor.objects.values_list('department', flat=True).distinct())))
    context = {
        'active': 'doctors',
        'doctors': doc_list,
        'departments': departments,
    }
    return render(request, 'admin_panel/doctors.html', context)

@role_required('ADMIN')
def doctor_add(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        specialty = request.POST.get('specialty', '').strip()
        department = request.POST.get('department', '').strip()
        qualification = request.POST.get('qualification', 'MBBS, MD').strip()
        experience = request.POST.get('experience_years', 5)
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        room_number = request.POST.get('room_number', '101').strip()
        fee = request.POST.get('consultation_fee', 500)
        
        if name and specialty and department:
            Doctor.objects.create(
                name=name if name.startswith('Dr.') else f"Dr. {name}",
                specialty=specialty,
                department=department,
                qualification=qualification,
                experience_years=int(experience) if str(experience).isdigit() else 5,
                phone=phone,
                email=email,
                room_number=room_number,
                consultation_fee=float(fee) if str(fee).replace('.','',1).isdigit() else 500.0,
                status='Active'
            )
            messages.success(request, f"{name} was added successfully!")
        else:
            messages.error(request, "Please fill in all required fields.")
    return redirect('admin_panel:doctors')

@role_required('ADMIN')
def doctor_delete(request, doctor_id):
    if request.method == 'POST':
        doc = get_object_or_404(Doctor, id=doctor_id)
        doc_name = doc.name
        doc.delete()
        messages.success(request, f"{doc_name} has been removed.")
    return redirect('admin_panel:doctors')

@role_required('ADMIN')
def patients(request):
    pat_list = Patient.objects.select_related('assigned_doctor').all()
    all_doctors = Doctor.objects.filter(status='Active')
    context = {
        'active': 'patients',
        'patients': pat_list,
        'doctors': all_doctors,
    }
    return render(request, 'admin_panel/patients.html', context)

@role_required('ADMIN')
def patient_add(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        age = request.POST.get('age', 30)
        gender = request.POST.get('gender', 'Male')
        blood_group = request.POST.get('blood_group', 'O+')
        phone = request.POST.get('phone', '').strip()
        email = request.POST.get('email', '').strip()
        address = request.POST.get('address', '').strip()
        emergency_contact = request.POST.get('emergency_contact', '').strip()
        allergies = request.POST.get('allergies', 'None').strip()
        doctor_id = request.POST.get('assigned_doctor')
        
        assigned_doctor = Doctor.objects.filter(id=doctor_id).first() if doctor_id else None
        
        if name and phone:
            Patient.objects.create(
                name=name,
                age=int(age) if str(age).isdigit() else 30,
                gender=gender,
                blood_group=blood_group,
                phone=phone,
                email=email,
                address=address,
                emergency_contact=emergency_contact,
                allergies=allergies,
                assigned_doctor=assigned_doctor,
                status='Active'
            )
            messages.success(request, f"Patient {name} was successfully registered!")
        else:
            messages.error(request, "Please provide patient name and contact number.")
    return redirect('admin_panel:patients')

@role_required('ADMIN')
def patient_delete(request, patient_id):
    if request.method == 'POST':
        pat = get_object_or_404(Patient, id=patient_id)
        pat_name = pat.name
        pat.delete()
        messages.success(request, f"Patient {pat_name} record has been deleted.")
    return redirect('admin_panel:patients')

@role_required('ADMIN')
def appointments(request):
    appts = Appointment.objects.select_related('patient', 'doctor').all()
    total_count = appts.count()
    confirmed_count = appts.filter(status='Confirmed').count()
    pending_count = appts.filter(status='Pending').count()
    cancelled_count = appts.filter(status='Cancelled').count()
    
    all_patients = Patient.objects.all()
    all_doctors = Doctor.objects.filter(status='Active')
    
    context = {
        'active': 'appointments',
        'appointments': appts,
        'total_count': total_count,
        'confirmed_count': confirmed_count,
        'pending_count': pending_count,
        'cancelled_count': cancelled_count,
        'patients': all_patients,
        'doctors': all_doctors,
    }
    return render(request, 'admin_panel/appointments.html', context)

@role_required('ADMIN')
def appointment_book(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        date_str = request.POST.get('appointment_date')
        time_str = request.POST.get('appointment_time', '10:00 AM')
        appt_type = request.POST.get('appointment_type', 'General Consultation')
        symptoms = request.POST.get('symptoms', '').strip()
        
        patient = get_object_or_404(Patient, id=patient_id)
        doctor = get_object_or_404(Doctor, id=doctor_id)
        
        Appointment.objects.create(
            patient=patient,
            doctor=doctor,
            appointment_date=date_str if date_str else datetime.date.today(),
            appointment_time=time_str,
            appointment_type=appt_type,
            symptoms=symptoms,
            status='Confirmed'
        )
        messages.success(request, f"Appointment booked for {patient.name} with {doctor.name}!")
    return redirect('admin_panel:appointments')

@role_required('ADMIN')
def appointment_status(request, appointment_id, status):
    appt = get_object_or_404(Appointment, id=appointment_id)
    if status in ['Confirmed', 'Pending', 'Cancelled', 'Completed']:
        appt.status = status
        appt.save()
        messages.success(request, f"Appointment #{appt.id} status updated to {status}.")
    else:
        messages.error(request, "Invalid status.")
    
    referer = request.META.get('HTTP_REFERER')
    if referer and 'admin-panel' in referer:
        return redirect(referer)
    return redirect('admin_panel:appointments')

@role_required('ADMIN')
def admissions(request):
    adms = Admission.objects.select_related('patient', 'doctor', 'room').all()
    total_admitted = adms.filter(status='Admitted').count()
    total_discharged = adms.filter(status='Discharged').count()
    icu_count = adms.filter(status='Admitted', room__room_type='ICU').count()
    
    all_patients = Patient.objects.all()
    all_doctors = Doctor.objects.filter(status='Active')
    available_rooms = Room.objects.filter(status='Available')
    
    context = {
        'active': 'admissions',
        'admissions': adms,
        'total_admitted': total_admitted,
        'total_discharged': total_discharged,
        'icu_count': icu_count,
        'patients': all_patients,
        'doctors': all_doctors,
        'rooms': available_rooms,
    }
    return render(request, 'admin_panel/admissions.html', context)

@role_required('ADMIN')
def admit_patient(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        room_id = request.POST.get('room_id')
        bed_number = request.POST.get('bed_number', 'Bed 1').strip()
        reason = request.POST.get('reason', '').strip()
        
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
        
        messages.success(request, f"{patient.name} has been admitted to Room {room.room_number} ({bed_number})!")
    return redirect('admin_panel:admissions')

@role_required('ADMIN')
def discharge_patient(request, admission_id):
    if request.method == 'POST':
        adm = get_object_or_404(Admission, id=admission_id)
        adm.status = 'Discharged'
        adm.discharge_date = datetime.date.today()
        adm.save()
        
        if adm.room and adm.room.occupied_beds > 0:
            adm.room.occupied_beds -= 1
            adm.room.update_occupancy()
            
        messages.success(request, f"{adm.patient.name} has been successfully discharged.")
    return redirect('admin_panel:admissions')

@role_required('ADMIN')
def rooms(request):
    room_list = Room.objects.all()
    total_rooms = room_list.count()
    total_beds = sum(r.bed_capacity for r in room_list)
    occupied_beds = sum(r.occupied_beds for r in room_list)
    available_beds = max(0, total_beds - occupied_beds)
    
    context = {
        'active': 'rooms',
        'rooms': room_list,
        'total_rooms': total_rooms,
        'total_beds': total_beds,
        'occupied_beds': occupied_beds,
        'available_beds': available_beds,
    }
    return render(request, 'admin_panel/rooms.html', context)

@role_required('ADMIN')
def room_add(request):
    if request.method == 'POST':
        room_number = request.POST.get('room_number', '').strip()
        room_type = request.POST.get('room_type', 'General Ward')
        floor = request.POST.get('floor', '1st Floor')
        bed_capacity = int(request.POST.get('bed_capacity', 4))
        price = float(request.POST.get('price_per_day', 1200))
        
        if room_number:
            Room.objects.create(
                room_number=room_number,
                room_type=room_type,
                floor=floor,
                bed_capacity=bed_capacity,
                price_per_day=price,
                status='Available'
            )
            messages.success(request, f"Room {room_number} ({room_type}) added successfully!")
        else:
            messages.error(request, "Room number is required.")
    return redirect('admin_panel:rooms')

@role_required('ADMIN')
def billing(request):
    invs = Invoice.objects.select_related('patient', 'doctor').all()
    total_amount = invs.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    paid_amount = invs.filter(payment_status='Paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    pending_amount = invs.filter(payment_status='Pending').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    all_patients = Patient.objects.all()
    all_doctors = Doctor.objects.filter(status='Active')
    
    context = {
        'active': 'billing',
        'invoices': invs,
        'total_amount': f"{total_amount:,.0f}",
        'paid_amount': f"{paid_amount:,.0f}",
        'pending_amount': f"{pending_amount:,.0f}",
        'patients': all_patients,
        'doctors': all_doctors,
    }
    return render(request, 'admin_panel/billing.html', context)

@role_required('ADMIN')
def invoice_add(request):
    if request.method == 'POST':
        patient_id = request.POST.get('patient_id')
        doctor_id = request.POST.get('doctor_id')
        consultation = float(request.POST.get('consultation_fee', 500) or 0)
        room_chg = float(request.POST.get('room_charge', 0) or 0)
        med_chg = float(request.POST.get('medicine_charge', 0) or 0)
        treatment_chg = float(request.POST.get('treatment_charge', 0) or 0)
        discount = float(request.POST.get('discount', 0) or 0)
        status = request.POST.get('payment_status', 'Paid')
        method = request.POST.get('payment_method', 'Cash')
        
        patient = get_object_or_404(Patient, id=patient_id)
        doctor = Doctor.objects.filter(id=doctor_id).first() if doctor_id else None
        
        count = Invoice.objects.count() + 1
        inv_num = f"INV-2026-{count:03d}"
        
        total = max(0, (consultation + room_chg + med_chg + treatment_chg) - discount)
        
        Invoice.objects.create(
            invoice_number=inv_num,
            patient=patient,
            doctor=doctor,
            consultation_fee=consultation,
            room_charge=room_chg,
            medicine_charge=med_chg,
            treatment_charge=treatment_chg,
            discount=discount,
            total_amount=total,
            payment_status=status,
            payment_method=method,
        )
        messages.success(request, f"Invoice {inv_num} generated for {patient.name} (₹{total:,.0f})!")
    return redirect('admin_panel:billing')

@role_required('ADMIN')
def pharmacy(request):
    meds = Medicine.objects.all()
    low_stock_meds = meds.filter(stock__lt=20)
    
    context = {
        'active': 'pharmacy',
        'medicines': meds,
        'low_stock_meds': low_stock_meds,
    }
    return render(request, 'admin_panel/pharmacy.html', context)

@role_required('ADMIN')
def medicine_add(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        category = request.POST.get('category', 'Tablet')
        manufacturer = request.POST.get('manufacturer', 'Pharma Lab')
        price = float(request.POST.get('price', 50) or 50)
        stock = int(request.POST.get('stock', 100) or 100)
        batch = request.POST.get('batch_number', 'BCH-1001')
        expiry = request.POST.get('expiry_date')
        
        if name and expiry:
            med = Medicine.objects.create(
                name=name,
                category=category,
                manufacturer=manufacturer,
                price=price,
                stock=stock,
                batch_number=batch,
                expiry_date=expiry,
            )
            med.update_status()
            messages.success(request, f"Medicine {name} added to pharmacy inventory!")
        else:
            messages.error(request, "Name and Expiry Date are required.")
    return redirect('admin_panel:pharmacy')

@role_required('ADMIN')
def medicine_delete(request, medicine_id):
    if request.method == 'POST':
        med = get_object_or_404(Medicine, id=medicine_id)
        med_name = med.name
        med.delete()
        messages.success(request, f"{med_name} removed from inventory.")
    return redirect('admin_panel:pharmacy')

@role_required('ADMIN')
def reports(request):
    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.count()
    total_appts = Appointment.objects.count()
    
    # Revenue stats
    total_revenue = Invoice.objects.filter(payment_status='Paid').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    pending_revenue = Invoice.objects.filter(payment_status='Pending').aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    all_invoice_sum = Invoice.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    avg_invoice = (all_invoice_sum / total_patients) if total_patients else 0
    
    # Appointments stats
    confirmed_appts = Appointment.objects.filter(status='Confirmed').count()
    pending_appts = Appointment.objects.filter(status='Pending').count()
    cancelled_appts = Appointment.objects.filter(status='Cancelled').count()
    
    # Room & Bed occupancy stats
    rooms = Room.objects.all()
    total_beds = sum(r.bed_capacity for r in rooms) or 1
    occupied_beds = sum(r.occupied_beds for r in rooms)
    available_beds = max(0, total_beds - occupied_beds)
    occupancy_pct = int((occupied_beds / total_beds) * 100) if total_beds else 0
    
    # Admissions stats
    total_admitted = Admission.objects.filter(status='Admitted').count()
    total_discharged = Admission.objects.filter(status='Discharged').count()
    
    # Department wise doctors
    departments_stat = Doctor.objects.values('department').annotate(count=Count('id')).order_by('-count')
    
    # Blood group distribution
    blood_groups_stat = Patient.objects.values('blood_group').annotate(count=Count('id')).order_by('-count')
    
    # Pharmacy stock stats
    total_medicines = Medicine.objects.count()
    low_stock_count = Medicine.objects.filter(stock__lt=20).count()
    
    context = {
        'active': 'reports',
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_appts': total_appts,
        'total_revenue': f"{total_revenue:,.0f}",
        'pending_revenue': f"{pending_revenue:,.0f}",
        'avg_invoice': f"{avg_invoice:,.0f}",
        'confirmed_appts': confirmed_appts,
        'pending_appts': pending_appts,
        'cancelled_appts': cancelled_appts,
        'total_beds': total_beds,
        'occupied_beds': occupied_beds,
        'available_beds': available_beds,
        'occupancy_pct': occupancy_pct,
        'total_admitted': total_admitted,
        'total_discharged': total_discharged,
        'departments_stat': departments_stat,
        'blood_groups_stat': blood_groups_stat,
        'total_medicines': total_medicines,
        'low_stock_count': low_stock_count,
    }
    return render(request, 'admin_panel/reports.html', context)
