from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class MedicalRecord(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='medical_records'
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='medical_records'
    )
    diagnosis = models.CharField(max_length=250)
    symptoms = models.TextField(blank=True)
    doctor_notes = models.TextField(blank=True)
    treatment_plan = models.TextField(blank=True)
    test_results = models.TextField(blank=True)
    record_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-record_date']

    def __str__(self):
        return f"{self.patient.name} - {self.diagnosis} ({self.record_date})"
