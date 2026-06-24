from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_appointment, name='book'),
    path('success/', views.success, name='success'),
    path('appointments/', views.appointment_list, name='appointment_list'),
]