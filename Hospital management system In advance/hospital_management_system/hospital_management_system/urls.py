"""
URL configuration for hospital_management_system project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import home

urlpatterns = [
    path('', home, name='home'),
    # Django Admin
    path('admin/', admin.site.urls),

    # Accounts
    path('accounts/', include('accounts.urls')),

    # Admin Panel
    path('admin-panel/', include('admin_panel.urls')),

    # Doctor
    path('doctors/', include('doctors.urls')),

    # Patient
    path('patients/', include('patients.urls')),

    # Appointments
    path('appointments/', include('appointments.urls')),

    # Admissions
    path('admissions/', include('admissions.urls')),

    # Medical Records
    path('medical-records/', include('medical_records.urls')),

    # Prescriptions
    path('prescriptions/', include('prescriptions.urls')),

    # Billing
    path('billing/', include('billing.urls')),

    # Rooms
    path('rooms/', include('rooms.urls')),

    # Pharmacy
    path('pharmacy/', include('pharmacy.urls')),

    # AI Chatbot
    path('chatbot/', include('chatbot.urls')),

    # REST API
    path('api/', include('api.urls')),
]


# Serve uploaded media files during development
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )