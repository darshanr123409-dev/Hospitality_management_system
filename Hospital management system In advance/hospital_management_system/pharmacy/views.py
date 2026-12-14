from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Medicine

def index(request):
    if request.user.is_authenticated and request.user.role == 'ADMIN':
        return redirect('admin_panel:pharmacy')
    medicines = Medicine.objects.all()
    return render(request, 'admin_panel/pharmacy.html', {'medicines': medicines, 'active': 'pharmacy'})

def add(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category', 'Tablet')
        price = request.POST.get('price', 50)
        stock = request.POST.get('stock', 100)
        expiry_date = request.POST.get('expiry_date')
        
        Medicine.objects.create(
            name=name,
            category=category,
            price=float(price),
            stock=int(stock),
            expiry_date=expiry_date,
            status='In Stock'
        )
        messages.success(request, f"Medicine {name} added to pharmacy.")
    return redirect('pharmacy:index')
