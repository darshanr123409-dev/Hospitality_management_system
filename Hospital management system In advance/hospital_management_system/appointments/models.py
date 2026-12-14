from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]
    TYPE_CHOICES = [
        ('General Consultation', 'General Consultation'),
        ('Follow-up Visit', 'Follow-up Visit'),
        ('Routine Checkup', 'Routine Checkup'),
        ('Emergency Consultation', 'Emergency Consultation'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    appointment_date = models.DateField()
    appointment_time = models.CharField(max_length=50, default='10:00 AM')
    appointment_type = models.CharField(max_length=60, choices=TYPE_CHOICES, default='General Consultation')
    symptoms = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-appointment_date', 'appointment_time']

    def __str__(self):
        return f"{self.patient.name} with {self.doctor.name} on {self.appointment_date} ({self.status})"
