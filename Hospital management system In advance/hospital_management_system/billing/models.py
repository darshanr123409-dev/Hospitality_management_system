from django.db import models
from patients.models import Patient
from doctors.models import Doctor

class Invoice(models.Model):
    PAYMENT_STATUS_CHOICES = [
        ('Paid', 'Paid'),
        ('Pending', 'Pending'),
        ('Overdue', 'Overdue'),
    ]
    PAYMENT_METHOD_CHOICES = [
        ('Cash', 'Cash'),
        ('Credit Card', 'Credit Card'),
        ('UPI / Online', 'UPI / Online'),
        ('Insurance', 'Insurance'),
    ]

    invoice_number = models.CharField(max_length=50, unique=True)
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name='invoices'
    )
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='invoices'
    )
    created_at = models.DateField(auto_now_add=True)
    due_date = models.DateField(null=True, blank=True)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=500.00)
    room_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    medicine_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    treatment_charge = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=500.00)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_STATUS_CHOICES, default='Paid')
    payment_method = models.CharField(max_length=50, choices=PAYMENT_METHOD_CHOICES, default='Cash')
    notes = models.TextField(blank=True, default='Thank you for choosing our hospital.')

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.invoice_number} - {self.patient.name} (₹{self.total_amount})"

    def calculate_total(self):
        subtotal = self.consultation_fee + self.room_charge + self.medicine_charge + self.treatment_charge
        self.total_amount = max(0, subtotal - self.discount)
        return self.total_amount
