from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Invoice
from patients.models import Patient
from doctors.models import Doctor

def index(request):
    if request.user.is_authenticated:
        if request.user.role == 'ADMIN':
            return redirect('admin_panel:billing')
        elif request.user.role == 'PATIENT':
            return redirect('patients:invoice')
    invoices = Invoice.objects.select_related('patient', 'doctor').all()
    return render(request, 'admin_panel/billing.html', {'invoices': invoices, 'active': 'billing'})

def detail(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    return render(request, 'patients/invoice.html', {'invoice': invoice, 'active': 'invoice'})

def update_status(request, pk, status):
    invoice = get_object_or_404(Invoice, pk=pk)
    if status in ['Paid', 'Pending', 'Overdue']:
        invoice.payment_status = status
        invoice.save()
        messages.success(request, f"Invoice #{invoice.invoice_number} marked as {status}.")
    return redirect('billing:index')
