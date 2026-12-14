from django.db import models
from django.conf import settings

class Doctor(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='doctor_profile'
    )
    name = models.CharField(max_length=120)
    specialty = models.CharField(max_length=120)
    department = models.CharField(max_length=100)
    qualification = models.CharField(max_length=150, default='MBBS, MD')
    experience_years = models.PositiveIntegerField(default=5)
    phone = models.CharField(max_length=25)
    email = models.EmailField(blank=True)
    room_number = models.CharField(max_length=20, default='101')
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=500.00)
    status = models.CharField(
        max_length=20,
        choices=[('Active', 'Active'), ('Inactive', 'Inactive')],
        default='Active'
    )
    bio = models.TextField(blank=True, default='Experienced specialist dedicated to patient wellness and advanced care.')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.specialty})"

    @property
    def initials(self):
        parts = self.name.replace('Dr.', '').strip().split()
        if len(parts) >= 2:
            return f"{parts[0][0]}{parts[1][0]}".upper()
        elif len(parts) == 1 and len(parts[0]) > 0:
            return parts[0][:2].upper()
        return "DR"
