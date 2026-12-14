from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Room

def index(request):
    if request.user.is_authenticated and request.user.role == 'ADMIN':
        return redirect('admin_panel:rooms')
    rooms = Room.objects.all()
    return render(request, 'admin_panel/rooms.html', {'rooms': rooms, 'active': 'rooms'})

def add(request):
    if request.method == 'POST':
        room_number = request.POST.get('room_number')
        room_type = request.POST.get('room_type', 'General Ward')
        bed_capacity = request.POST.get('bed_capacity', 4)
        price = request.POST.get('price_per_day', 1200)
        
        Room.objects.create(
            room_number=room_number,
            room_type=room_type,
            bed_capacity=int(bed_capacity),
            price_per_day=float(price),
            status='Available'
        )
        messages.success(request, f"Room {room_number} added.")
    return redirect('rooms:index')
