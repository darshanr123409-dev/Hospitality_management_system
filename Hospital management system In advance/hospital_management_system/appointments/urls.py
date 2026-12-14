from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('', views.index, name='index'),
    path('book/', views.book, name='book'),
    path('<int:pk>/cancel/', views.cancel, name='cancel'),
    path('<int:pk>/confirm/', views.confirm, name='confirm'),
]
