from django.db import models
from patients.models import Patient
from doctors.models import Doctor
from rooms.models import Room

class Admission(models.Model):
    STATUS_CHOICES = [
        ('Admitted', 'Admitted'),
        ('Discharged', 'Discharged'),
        ('Transferred', 'Transferred'),
    ]

    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='admissions'
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.CASCADE,
        related_name='admissions'
    )
    room = models.ForeignKey(
        Room,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='admissions'
    )
    bed_number = models.CharField(max_length=20, default='Bed 1')
    admission_date = models.DateField()
    discharge_date = models.DateField(null=True, blank=True)
    reason = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Admitted')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-admission_date']

    def __str__(self):
        return f"{self.patient.name} - Room {self.room.room_number if self.room else 'N/A'} ({self.status})"
