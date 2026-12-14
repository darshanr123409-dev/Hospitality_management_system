from django.urls import path
from . import views

app_name = 'admissions'

urlpatterns = [
    path('', views.index, name='index'),
    path('admit/', views.admit, name='admit'),
    path('<int:pk>/discharge/', views.discharge, name='discharge'),
]
