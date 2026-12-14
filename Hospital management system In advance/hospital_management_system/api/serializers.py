from rest_framework import serializers
from doctors.models import Doctor
from patients.models import Patient
from appointments.models import Appointment
from rooms.models import Room
from billing.models import Invoice
from pharmacy.models import Medicine

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'

class PatientSerializer(serializers.ModelSerializer):
    assigned_doctor_name = serializers.ReadOnlyField(source='assigned_doctor.name')

    class Meta:
        model = Patient
        fields = '__all__'

class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.ReadOnlyField(source='patient.name')
    doctor_name = serializers.ReadOnlyField(source='doctor.name')

    class Meta:
        model = Appointment
        fields = '__all__'

class RoomSerializer(serializers.ModelSerializer):
    available_beds = serializers.ReadOnlyField()

    class Meta:
        model = Room
        fields = '__all__'

class InvoiceSerializer(serializers.ModelSerializer):
    patient_name = serializers.ReadOnlyField(source='patient.name')

    class Meta:
        model = Invoice
        fields = '__all__'

class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = '__all__'

