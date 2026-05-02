from django.urls import path
from .views import patient_list, vital_list, device_list, register_user

urlpatterns = [
    # --- Authentication / Registration ---
    path('register/', register_user, name='register'),
    
    # --- QuickCare System Endpoints ---
    path('patients/', patient_list, name='patient-list'),
    path('vitals/', vital_list, name='vital-list'),
    path('devices/', device_list, name='device-list'),
]