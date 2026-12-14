from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

app_name = 'api'

router = DefaultRouter()
router.register(r'doctors', views.DoctorViewSet, basename='doctor')
router.register(r'patients', views.PatientViewSet, basename='patient')
router.register(r'appointments', views.AppointmentViewSet, basename='appointment')
router.register(r'rooms', views.RoomViewSet, basename='room')
router.register(r'invoices', views.InvoiceViewSet, basename='invoice')
router.register(r'medicines', views.MedicineViewSet, basename='medicine')

urlpatterns = [
    path('', include(router.urls)),
]
