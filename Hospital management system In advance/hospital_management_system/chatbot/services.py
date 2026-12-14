from doctors.models import Doctor
from rooms.models import Room
from pharmacy.models import Medicine

def get_chatbot_response(query):
    q = query.lower().strip()
    
    if any(w in q for w in ['hello', 'hi', 'hey', 'greetings']):
        return (
            "Hello! 👋 I'm your **Hospital AI Assistant**. How may I help you today?\n\n"
            "You can ask me about:\n"
            "• 📅 **Book an Appointment**\n"
            "• 👨‍⚕️ **Available Doctors & Specialties**\n"
            "• 🚨 **Emergency Services & Helplines**\n"
            "• 🛏️ **Rooms, Wards & Admissions**\n"
            "• 💊 **Pharmacy & Medicines**\n"
            "• 💳 **Hospital Billing & Invoices**"
        )
    
    if any(w in q for w in ['doctor', 'specialist', 'cardiologist', 'neurologist', 'pediatrician', 'orthopedic']):
        docs = Doctor.objects.filter(status='Active')
        if docs.exists():
            doc_lines = "\n".join([f"• **{d.name}** — {d.specialty} ({d.department}, Room {d.room_number}, Fee: ₹{d.consultation_fee:,.0f})" for d in docs[:5]])
            return (
                f"Here are our active specialist doctors:\n\n{doc_lines}\n\n"
                "👉 You can book an appointment directly from your **Patient Portal** under *Book Appointment*."
            )
        return "Our medical team includes specialists in Cardiology, Neurology, Pediatrics, Orthopedics, and General Medicine. Please visit the Doctors page to view all profiles."
    
    if any(w in q for w in ['appointment', 'book', 'schedule', 'consult']):
        return (
            "### How to Book an Appointment:\n"
            "1. Log in to your **Patient Account**.\n"
            "2. Navigate to **Book Appointment** in the left menu.\n"
            "3. Select your preferred doctor, date, and preferred time slot.\n"
            "4. Describe any symptoms and submit!\n\n"
            "💡 *Tip:* In emergencies, please call our 24/7 hotline at **+91 98765 43210**."
        )

    if any(w in q for w in ['emergency', 'urgent', 'ambulance', 'helpline', 'casualty']):
        return (
            "🚨 **24/7 EMERGENCY & TRAUMA CARE** 🚨\n\n"
            "• **Emergency Hotline:** +91 98765 43210\n"
            "• **Ambulance Service:** 108 / +91 98765 00000\n"
            "• **Casualty Location:** Ground Floor, Block A\n"
            "• **ICU Facility:** 3rd Floor (Equipped with ventilators & critical care monitors)\n\n"
            "Please proceed directly to the casualty wing for immediate triage."
        )

    if any(w in q for w in ['room', 'bed', 'ward', 'icu', 'admission']):
        rooms = Room.objects.all()
        avail = sum(r.available_beds for r in rooms)
        return (
            f"### Hospital Bed & Room Availability:\n"
            f"• Currently **{avail} beds available** across General Ward, Private Rooms, and ICU.\n"
            "• **General Ward:** ₹1,200/day\n"
            "• **Private Room:** ₹3,500/day\n"
            "• **ICU (Intensive Care):** ₹6,000/day\n\n"
            "Admissions can be processed through the Admin Reception or patient desk."
        )

    if any(w in q for w in ['bill', 'invoice', 'payment', 'charge', 'cost', 'fee']):
        return (
            "### Billing & Payments:\n"
            "• All consultation, bed charges, and medicine expenses are consolidated into a single itemized invoice.\n"
            "• Payment methods accepted: **Cash, Credit/Debit Cards, UPI, and TPA Health Insurance**.\n"
            "• Patients can download or print their official invoice at any time from the **My Invoice** section in their portal."
        )

    if any(w in q for w in ['medicine', 'pharmacy', 'drug', 'stock']):
        meds = Medicine.objects.filter(status='In Stock')[:4]
        med_list = ", ".join([m.name for m in meds])
        return (
            f"### Hospital Pharmacy:\n"
            "Our in-house 24/7 pharmacy dispenses doctor-prescribed medications.\n"
            f"Common available medicines include: {med_list} and many more.\n"
            "All prescribed drugs can be collected directly from the pharmacy counter on the 1st floor."
        )

    if any(w in q for w in ['fever', 'headache', 'pain', 'cough', 'cold', 'symptom']):
        return (
            "⚠️ **Clinical Guidance Note:**\n"
            "For mild fever, headache, or cold symptoms, ensure adequate hydration and rest.\n\n"
            "If symptoms persist beyond 24-48 hours, exceed 101°F, or include chest tightness or shortness of breath, "
            "please **immediately schedule an in-person consultation with our General Physician or visit the Emergency Ward**.\n\n"
            "*Disclaimer: This assistant provides general hospital guidance and cannot replace clinical medical diagnosis by a certified physician.*"
        )
    
    if any(w in q for w in ['time', 'hours', 'timing', 'visit']):
        return (
            "### Hospital Operating Hours:\n"
            "• **Outpatient (OPD):** Monday – Saturday, 8:00 AM – 8:00 PM\n"
            "• **Inpatient Visiting Hours:** 4:00 PM – 7:00 PM Daily\n"
            "• **Emergency, ICU & Trauma:** Open **24 Hours / 7 Days a Week**\n"
            "• **Pharmacy:** 24/7 Continuous Service"
        )

    return (
        f"Thank you for contacting MediCore Hospital. Regarding '{query}', our team is here to assist you.\n\n"
        "• For appointments: Go to **Book Appointment**\n"
        "• For doctor consultations: Go to **Our Doctors**\n"
        "• For immediate medical assistance, please contact our helpline at **+91 98765 43210**."
    )

