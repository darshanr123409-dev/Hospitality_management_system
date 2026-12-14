from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class Prescription(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='prescriptions'
    )
    medicine_name = models.CharField(max_length=200)
    dosage = models.CharField(max_length=100, default='1 tablet twice daily')
    duration = models.CharField(max_length=100, default='5 days')
    instructions = models.TextField(blank=True, default='Take after meals with warm water.')
    prescribed_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-prescribed_date']

    def __str__(self):
        return f"{self.medicine_name} for {self.patient.name} by {self.doctor.name}"
