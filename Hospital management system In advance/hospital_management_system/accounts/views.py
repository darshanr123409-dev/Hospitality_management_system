from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import User
from patients.models import Patient
from doctors.models import Doctor


def login_view(request):
    """Handle user login with role-based redirection."""
    if request.user.is_authenticated:
        role = request.user.role
        if role == 'ADMIN':
            return redirect('admin_panel:dashboard')
        elif role == 'DOCTOR':
            return redirect('doctors:dashboard')
        else:
            return redirect('patients:dashboard')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Please enter both username and password.')
            return render(request, 'accounts/login.html')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            role = user.role
            if role == 'ADMIN':
                return redirect('admin_panel:dashboard')
            elif role == 'DOCTOR':
                return redirect('doctors:dashboard')
            else:
                return redirect('patients:dashboard')
        else:
            messages.error(request, 'Invalid username or password. Please try again.')

    return render(request, 'accounts/login.html')


def signup_view(request):
    """Handle new user registration."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username        = request.POST.get('username', '').strip()
        email           = request.POST.get('email', '').strip()
        first_name      = request.POST.get('first_name', '').strip()
        last_name       = request.POST.get('last_name', '').strip()
        mobile          = request.POST.get('mobile', '').strip()
        address         = request.POST.get('address', '').strip()
        role            = request.POST.get('role', 'PATIENT')
        password        = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        # Basic validation
        if not username:
            messages.error(request, 'Username is required.')
            return render(request, 'accounts/signup.html')

        if not email:
            messages.error(request, 'Email address is required.')
            return render(request, 'accounts/signup.html')

        if not password:
            messages.error(request, 'Password is required.')
            return render(request, 'accounts/signup.html')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match. Please try again.')
            return render(request, 'accounts/signup.html')

        if len(password) < 6:
            messages.error(request, 'Password must be at least 6 characters long.')
            return render(request, 'accounts/signup.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already taken. Please choose another.')
            return render(request, 'accounts/signup.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'accounts/signup.html')

        if role not in ('DOCTOR', 'PATIENT'):
            role = 'PATIENT'

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role=role,
            mobile=mobile,
            address=address,
        )
        if role == 'PATIENT':
            Patient.objects.create(
                user=user,
                name=' '.join(part for part in (first_name, last_name) if part).strip() or username,
                phone=mobile or 'Not provided',
                email=email,
                address=address,
            )
        elif role == 'DOCTOR':
            doctor_name = ' '.join(part for part in (first_name, last_name) if part).strip() or username
            Doctor.objects.create(
                user=user,
                name='Dr. ' + doctor_name,
                specialty='General Medicine',
                department='General Medicine',
                phone=mobile or 'Not provided',
                email=email,
            )
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('accounts:login')

    return render(request, 'accounts/signup.html')


@login_required(login_url='accounts:login')
def profile_view(request):
    """Display and edit the authenticated user's profile."""
    user = request.user

    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name  = request.POST.get('last_name', '').strip()
        email      = request.POST.get('email', '').strip()
        mobile     = request.POST.get('mobile', '').strip()
        address    = request.POST.get('address', '').strip()

        user.first_name = first_name
        user.last_name  = last_name
        user.email      = email
        user.mobile     = mobile
        user.address    = address
        user.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('accounts:profile')

    return render(request, 'accounts/profile.html', {'user_obj': user})


def logout_view(request):
    """Log the user out and redirect to login page."""
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('accounts:login')