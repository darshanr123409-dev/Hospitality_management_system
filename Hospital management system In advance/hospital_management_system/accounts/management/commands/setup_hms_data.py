import datetime
from django.core.management.base import BaseCommand
from accounts.models import User
from doctors.models import Doctor
from patients.models import Patient
from rooms.models import Room
from appointments.models import Appointment
from admissions.models import Admission
from prescriptions.models import Prescription
from medical_records.models import MedicalRecord
from pharmacy.models import Medicine
from billing.models import Invoice

class Command(BaseCommand):
    help = 'Seeds complete realistic data and demo accounts for Hospital Management System'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE("Seeding HMS database..."))

        # 1. Demo Accounts
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@hospital.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'ADMIN',
                'is_staff': True,
                'is_superuser': True,
                'is_approved': True,
                'mobile': '+91 98765 43210',
                'address': 'Hospital Admin Headquarters, Block A',
            }
        )
        admin_user.set_password('admin123')
        admin_user.role = 'ADMIN'
        admin_user.is_staff = True
        admin_user.is_superuser = True
        admin_user.is_approved = True
        admin_user.save()

        doctor_user, _ = User.objects.get_or_create(
            username='dr_smith',
            defaults={
                'email': 'dr.smith@hospital.com',
                'first_name': 'David',
                'last_name': 'Smith',
                'role': 'DOCTOR',
                'is_approved': True,
                'mobile': '+91 98123 45678',
                'address': 'Senior Doctor Quarters, Block C',
            }
        )
        doctor_user.set_password('doctor123')
        doctor_user.role = 'DOCTOR'
        doctor_user.is_approved = True
        doctor_user.save()

        patient_user, _ = User.objects.get_or_create(
            username='rahul_sharma',
            defaults={
                'email': 'rahul.sharma@example.com',
                'first_name': 'Rahul',
                'last_name': 'Sharma',
                'role': 'PATIENT',
                'is_approved': True,
                'mobile': '+91 98765 12345',
                'address': 'Flat 402, Green Valley Apartments, Mumbai',
            }
        )
        patient_user.set_password('patient123')
        patient_user.role = 'PATIENT'
        patient_user.is_approved = True
        patient_user.save()

        # 2. Doctors
        doctors_data = [
            {
                'user': doctor_user,
                'name': 'Dr. David Smith',
                'specialty': 'Senior Cardiologist',
                'department': 'Cardiology',
                'qualification': 'MBBS, MD, DM (Cardiology), FACC',
                'experience_years': 14,
                'phone': '+91 98123 45678',
                'email': 'dr.smith@hospital.com',
                'room_number': '104',
                'consultation_fee': 800.00,
                'status': 'Active',
            },
            {
                'name': 'Dr. Suresh Kumar',
                'specialty': 'Chief Neurologist',
                'department': 'Neurology',
                'qualification': 'MBBS, MD, DM (Neurology)',
                'experience_years': 12,
                'phone': '+91 91234 56789',
                'email': 'suresh.kumar@hospital.com',
                'room_number': '201',
                'consultation_fee': 900.00,
                'status': 'Active',
            },
            {
                'name': 'Dr. Neha Joshi',
                'specialty': 'Pediatric Specialist',
                'department': 'Pediatrics',
                'qualification': 'MBBS, MD (Pediatrics), DCH',
                'experience_years': 8,
                'phone': '+91 87654 32109',
                'email': 'neha.joshi@hospital.com',
                'room_number': '108',
                'consultation_fee': 600.00,
                'status': 'Active',
            },
            {
                'name': 'Dr. Arun Singh',
                'specialty': 'Orthopedic Surgeon',
                'department': 'Orthopedics',
                'qualification': 'MBBS, MS (Orthopedics), MCh',
                'experience_years': 15,
                'phone': '+91 94567 89012',
                'email': 'arun.singh@hospital.com',
                'room_number': '302',
                'consultation_fee': 750.00,
                'status': 'Active',
            },
            {
                'name': 'Dr. Priya Mehta',
                'specialty': 'Senior Dermatologist',
                'department': 'Dermatology',
                'qualification': 'MBBS, MD (Dermatology, Venereology)',
                'experience_years': 9,
                'phone': '+91 93456 78901',
                'email': 'priya.mehta@hospital.com',
                'room_number': '112',
                'consultation_fee': 650.00,
                'status': 'Active',
            },
            {
                'name': 'Dr. Rajesh Verma',
                'specialty': 'General Medicine & Critical Care',
                'department': 'General Medicine',
                'qualification': 'MBBS, MD (General Medicine)',
                'experience_years': 11,
                'phone': '+91 92345 67890',
                'email': 'rajesh.verma@hospital.com',
                'room_number': '102',
                'consultation_fee': 500.00,
                'status': 'Active',
            },
        ]

        doctors_objs = []
        for d in doctors_data:
            doc, _ = Doctor.objects.update_or_create(name=d['name'], defaults=d)
            doctors_objs.append(doc)

        # 3. Patients
        patients_data = [
            {
                'user': patient_user,
                'name': 'Rahul Sharma',
                'age': 28,
                'gender': 'Male',
                'blood_group': 'O+',
                'phone': '+91 98765 12345',
                'email': 'rahul.sharma@example.com',
                'address': 'Flat 402, Green Valley Apartments, Mumbai',
                'emergency_contact': '+91 98765 54321 (Spouse)',
                'allergies': 'Penicillin, Dust',
                'assigned_doctor': doctors_objs[0],
                'status': 'Active',
            },
            {
                'name': 'Sneha Patel',
                'age': 34,
                'gender': 'Female',
                'blood_group': 'B+',
                'phone': '+91 97654 32109',
                'email': 'sneha.patel@example.com',
                'address': '12 Rosewood Lane, Pune',
                'emergency_contact': '+91 97654 99999 (Father)',
                'allergies': 'Sulfa drugs',
                'assigned_doctor': doctors_objs[1],
                'status': 'Active',
            },
            {
                'name': 'Vikram Rao',
                'age': 45,
                'gender': 'Male',
                'blood_group': 'A+',
                'phone': '+91 96543 21098',
                'email': 'vikram.rao@example.com',
                'address': '45 Lake View Residency, Bangalore',
                'emergency_contact': '+91 96543 88888 (Brother)',
                'allergies': 'None',
                'assigned_doctor': doctors_objs[3],
                'status': 'Active',
            },
            {
                'name': 'Anjali Desai',
                'age': 29,
                'gender': 'Female',
                'blood_group': 'AB+',
                'phone': '+91 95432 10987',
                'email': 'anjali.desai@example.com',
                'address': '78 Sunrise Enclave, Ahmedabad',
                'emergency_contact': '+91 95432 77777 (Mother)',
                'allergies': 'Aspirin',
                'assigned_doctor': doctors_objs[2],
                'status': 'Active',
            },
            {
                'name': 'Mohammed Ali',
                'age': 52,
                'gender': 'Male',
                'blood_group': 'O-',
                'phone': '+91 94321 09876',
                'email': 'm.ali@example.com',
                'address': '23 Hill Top Colony, Hyderabad',
                'emergency_contact': '+91 94321 66666 (Son)',
                'allergies': 'None',
                'assigned_doctor': doctors_objs[5],
                'status': 'Active',
            },
            {
                'name': 'Pooja Sharma',
                'age': 24,
                'gender': 'Female',
                'blood_group': 'B-',
                'phone': '+91 93210 98765',
                'email': 'pooja.s@example.com',
                'address': '90 Model Town, Delhi',
                'emergency_contact': '+91 93210 55555 (Spouse)',
                'allergies': 'Ibuprofen',
                'assigned_doctor': doctors_objs[4],
                'status': 'Active',
            },
        ]

        patients_objs = []
        for p in patients_data:
            pat, _ = Patient.objects.update_or_create(name=p['name'], defaults=p)
            patients_objs.append(pat)

        # 4. Rooms
        rooms_data = [
            {'room_number': '101', 'room_type': 'General Ward', 'floor': '1st Floor', 'bed_capacity': 4, 'occupied_beds': 2, 'price_per_day': 1200.00, 'status': 'Available'},
            {'room_number': '102', 'room_type': 'General Ward', 'floor': '1st Floor', 'bed_capacity': 4, 'occupied_beds': 1, 'price_per_day': 1200.00, 'status': 'Available'},
            {'room_number': '201', 'room_type': 'Private Room', 'floor': '2nd Floor', 'bed_capacity': 1, 'occupied_beds': 1, 'price_per_day': 3500.00, 'status': 'Full'},
            {'room_number': '202', 'room_type': 'Private Room', 'floor': '2nd Floor', 'bed_capacity': 1, 'occupied_beds': 0, 'price_per_day': 3500.00, 'status': 'Available'},
            {'room_number': '301', 'room_type': 'ICU', 'floor': '3rd Floor', 'bed_capacity': 2, 'occupied_beds': 1, 'price_per_day': 6000.00, 'status': 'Available'},
            {'room_number': '302', 'room_type': 'ICU', 'floor': '3rd Floor', 'bed_capacity': 2, 'occupied_beds': 0, 'price_per_day': 6000.00, 'status': 'Available'},
        ]
        rooms_objs = []
        for r in rooms_data:
            room, _ = Room.objects.update_or_create(room_number=r['room_number'], defaults=r)
            rooms_objs.append(room)

        # 5. Admissions
        today = datetime.date.today()
        admissions_data = [
            {'patient': patients_objs[0], 'doctor': doctors_objs[0], 'room': rooms_objs[0], 'bed_number': 'Bed-1', 'admission_date': today - datetime.timedelta(days=2), 'reason': 'Severe chest tightness and cardiac evaluation', 'status': 'Admitted'},
            {'patient': patients_objs[1], 'doctor': doctors_objs[1], 'room': rooms_objs[1], 'bed_number': 'Bed-2', 'admission_date': today - datetime.timedelta(days=1), 'reason': 'Chronic neurological migraines & observation', 'status': 'Admitted'},
            {'patient': patients_objs[2], 'doctor': doctors_objs[3], 'room': rooms_objs[2], 'bed_number': 'Bed-1', 'admission_date': today - datetime.timedelta(days=4), 'reason': 'Post-operative knee arthroscopy recovery', 'status': 'Admitted'},
            {'patient': patients_objs[3], 'doctor': doctors_objs[2], 'room': rooms_objs[0], 'bed_number': 'Bed-3', 'admission_date': today - datetime.timedelta(days=5), 'discharge_date': today - datetime.timedelta(days=1), 'reason': 'Severe dehydration & viral gastroenteritis', 'status': 'Discharged'},
        ]
        for adm in admissions_data:
            Admission.objects.get_or_create(patient=adm['patient'], room=adm['room'], defaults=adm)

        # 6. Appointments
        appointments_data = [
            {'patient': patients_objs[0], 'doctor': doctors_objs[0], 'appointment_date': today, 'appointment_time': '09:30 AM', 'appointment_type': 'General Consultation', 'symptoms': 'Chest tightness and occasional palpitations', 'status': 'Confirmed'},
            {'patient': patients_objs[1], 'doctor': doctors_objs[1], 'appointment_date': today, 'appointment_time': '10:15 AM', 'appointment_type': 'Follow-up Visit', 'symptoms': 'Persistent migraine and sensitivity to bright light', 'status': 'Confirmed'},
            {'patient': patients_objs[2], 'doctor': doctors_objs[3], 'appointment_date': today, 'appointment_time': '11:00 AM', 'appointment_type': 'Routine Checkup', 'symptoms': 'Follow-up knee mobility assessment', 'status': 'Pending'},
            {'patient': patients_objs[3], 'doctor': doctors_objs[2], 'appointment_date': today, 'appointment_time': '11:45 AM', 'appointment_type': 'Emergency Consultation', 'symptoms': 'High fever 102F and loss of appetite in toddler', 'status': 'Confirmed'},
            {'patient': patients_objs[4], 'doctor': doctors_objs[5], 'appointment_date': today, 'appointment_time': '02:00 PM', 'appointment_type': 'General Consultation', 'symptoms': 'Persistent fatigue and fluctuating blood sugar', 'status': 'Pending'},
            {'patient': patients_objs[5], 'doctor': doctors_objs[4], 'appointment_date': today, 'appointment_time': '03:30 PM', 'appointment_type': 'General Consultation', 'symptoms': 'Allergic skin rash and dry patches', 'status': 'Confirmed'},
            {'patient': patients_objs[0], 'doctor': doctors_objs[5], 'appointment_date': today + datetime.timedelta(days=2), 'appointment_time': '10:00 AM', 'appointment_type': 'Routine Checkup', 'symptoms': 'Routine blood pressure review', 'status': 'Pending'},
        ]
        for appt in appointments_data:
            Appointment.objects.get_or_create(patient=appt['patient'], doctor=appt['doctor'], appointment_date=appt['appointment_date'], appointment_time=appt['appointment_time'], defaults=appt)

        # 7. Prescriptions
        prescriptions_data = [
            {'patient': patients_objs[0], 'doctor': doctors_objs[0], 'medicine_name': 'Atorvastatin 20mg', 'dosage': '1 Tablet once daily (Night)', 'duration': '30 Days', 'instructions': 'Take after dinner. Monitor lipid profile after 4 weeks.'},
            {'patient': patients_objs[0], 'doctor': doctors_objs[0], 'medicine_name': 'Aspirin 75mg', 'dosage': '1 Tablet once daily (Morning)', 'duration': '30 Days', 'instructions': 'Take after breakfast with plenty of water.'},
            {'patient': patients_objs[1], 'doctor': doctors_objs[1], 'medicine_name': 'Naproxen 500mg', 'dosage': '1 Tablet SOS during onset', 'duration': '10 Days', 'instructions': 'Do not take on empty stomach.'},
            {'patient': patients_objs[2], 'doctor': doctors_objs[3], 'medicine_name': 'Paracetamol 650mg', 'dosage': '1 Tablet thrice daily', 'duration': '5 Days', 'instructions': 'For post-op joint pain relief.'},
            {'patient': patients_objs[3], 'doctor': doctors_objs[2], 'medicine_name': 'Amoxicillin Oral Suspension', 'dosage': '5ml Twice daily', 'duration': '7 Days', 'instructions': 'Complete full antibiotic course.'},
        ]
        for pres in prescriptions_data:
            Prescription.objects.get_or_create(patient=pres['patient'], medicine_name=pres['medicine_name'], defaults=pres)

        # 8. Medical Records
        records_data = [
            {'patient': patients_objs[0], 'doctor': doctors_objs[0], 'diagnosis': 'Mild Coronary Artery Disease & Hypertension', 'symptoms': 'Chest tightness during exertion, elevated systolic BP 145/95', 'doctor_notes': 'ECG shows minor ST-T changes. Advised echo and lipid panel test.', 'treatment_plan': 'Low-sodium diet, Atorvastatin, 30 min brisk walk.'},
            {'patient': patients_objs[1], 'doctor': doctors_objs[1], 'diagnosis': 'Chronic Migraine without Aura', 'symptoms': 'Throbbing unilateral headache, photophobia', 'doctor_notes': 'Brain MRI clear. Stress and lack of sleep identified as triggers.', 'treatment_plan': 'Preventive magnesium, sleep hygiene, rescue Naproxen.'},
            {'patient': patients_objs[2], 'doctor': doctors_objs[3], 'diagnosis': 'Right Knee Medial Meniscus Tear (Post-Op)', 'symptoms': 'Mild postoperative swelling and stiffness', 'doctor_notes': 'Knee flexion improving to 90 degrees. No signs of infection.', 'treatment_plan': 'Physical therapy exercises 3x daily, ice pack compression.'},
            {'patient': patients_objs[3], 'doctor': doctors_objs[2], 'diagnosis': 'Acute Viral Pharyngitis', 'symptoms': 'Fever 101.5F, painful swallowing, inflamed tonsils', 'doctor_notes': 'Throat swab negative for strep. Supportive symptomatic treatment.', 'treatment_plan': 'Hydration, warm saline gargle, antipyretics.'},
        ]
        for rec in records_data:
            MedicalRecord.objects.get_or_create(patient=rec['patient'], diagnosis=rec['diagnosis'], defaults=rec)

        # 9. Pharmacy Medicines
        medicines_data = [
            {'name': 'Paracetamol 500mg', 'category': 'Tablet', 'manufacturer': 'GSK Pharma', 'price': 25.00, 'stock': 12, 'expiry_date': today + datetime.timedelta(days=365), 'status': 'Low Stock', 'description': 'Analgesic and antipyretic for pain and fever relief.'},
            {'name': 'Amoxicillin 250mg', 'category': 'Capsule', 'manufacturer': 'Cipla Ltd', 'price': 75.00, 'stock': 140, 'expiry_date': today + datetime.timedelta(days=450), 'status': 'In Stock', 'description': 'Broad spectrum antibiotic.'},
            {'name': 'Metformin 500mg', 'category': 'Tablet', 'manufacturer': 'Sun Pharma', 'price': 45.00, 'stock': 90, 'expiry_date': today + datetime.timedelta(days=600), 'status': 'In Stock', 'description': 'Anti-diabetic medicine for type 2 diabetes management.'},
            {'name': 'Atorvastatin 20mg', 'category': 'Tablet', 'manufacturer': 'Dr. Reddy', 'price': 120.00, 'stock': 65, 'expiry_date': today + datetime.timedelta(days=500), 'status': 'In Stock', 'description': 'Cholesterol lowering statin medication.'},
            {'name': 'Azithromycin 500mg', 'category': 'Tablet', 'manufacturer': 'Zydus', 'price': 95.00, 'stock': 15, 'expiry_date': today + datetime.timedelta(days=300), 'status': 'Low Stock', 'description': 'Macrolide antibiotic for respiratory tract infections.'},
            {'name': 'Pantoprazole 40mg', 'category': 'Tablet', 'manufacturer': 'Alkem Labs', 'price': 60.00, 'stock': 120, 'expiry_date': today + datetime.timedelta(days=700), 'status': 'In Stock', 'description': 'Proton pump inhibitor for acidity and GERD.'},
            {'name': 'Ascoril Cough Syrup 100ml', 'category': 'Syrup', 'manufacturer': 'Glenmark', 'price': 110.00, 'stock': 40, 'expiry_date': today + datetime.timedelta(days=360), 'status': 'In Stock', 'description': 'Expectorant cough syrup for chest congestion.'},
            {'name': 'Insulin Glargine 100IU', 'category': 'Injection', 'manufacturer': 'Sanofi', 'price': 450.00, 'stock': 28, 'expiry_date': today + datetime.timedelta(days=240), 'status': 'In Stock', 'description': 'Long-acting basal insulin.'},
        ]
        for med in medicines_data:
            Medicine.objects.update_or_create(name=med['name'], defaults=med)

        # 10. Invoices
        invoices_data = [
            {
                'invoice_number': 'INV-2026-001',
                'patient': patients_objs[0],
                'doctor': doctors_objs[0],
                'consultation_fee': 800.00,
                'room_charge': 2400.00,
                'medicine_charge': 195.00,
                'treatment_charge': 1500.00,
                'discount': 200.00,
                'total_amount': 4695.00,
                'payment_status': 'Paid',
                'payment_method': 'Credit Card',
                'due_date': today + datetime.timedelta(days=7),
            },
            {
                'invoice_number': 'INV-2026-002',
                'patient': patients_objs[1],
                'doctor': doctors_objs[1],
                'consultation_fee': 900.00,
                'room_charge': 1200.00,
                'medicine_charge': 140.00,
                'treatment_charge': 800.00,
                'discount': 0.00,
                'total_amount': 3040.00,
                'payment_status': 'Pending',
                'payment_method': 'UPI / Online',
                'due_date': today + datetime.timedelta(days=3),
            },
            {
                'invoice_number': 'INV-2026-003',
                'patient': patients_objs[2],
                'doctor': doctors_objs[3],
                'consultation_fee': 750.00,
                'room_charge': 7000.00,
                'medicine_charge': 350.00,
                'treatment_charge': 15000.00,
                'discount': 1000.00,
                'total_amount': 22100.00,
                'payment_status': 'Paid',
                'payment_method': 'Insurance',
                'due_date': today + datetime.timedelta(days=14),
            },
            {
                'invoice_number': 'INV-2026-004',
                'patient': patients_objs[3],
                'doctor': doctors_objs[2],
                'consultation_fee': 600.00,
                'room_charge': 2400.00,
                'medicine_charge': 180.00,
                'treatment_charge': 500.00,
                'discount': 100.00,
                'total_amount': 3580.00,
                'payment_status': 'Paid',
                'payment_method': 'Cash',
                'due_date': today,
            },
            {
                'invoice_number': 'INV-2026-005',
                'patient': patients_objs[4],
                'doctor': doctors_objs[5],
                'consultation_fee': 500.00,
                'room_charge': 0.00,
                'medicine_charge': 220.00,
                'treatment_charge': 300.00,
                'discount': 0.00,
                'total_amount': 1020.00,
                'payment_status': 'Pending',
                'payment_method': 'Cash',
                'due_date': today + datetime.timedelta(days=5),
            },
        ]
        for inv in invoices_data:
            Invoice.objects.update_or_create(invoice_number=inv['invoice_number'], defaults=inv)

        self.stdout.write(self.style.SUCCESS("Successfully seeded all HMS data and demo users!"))

