from django.urls import path
from .views import patient_list, vital_list, device_list

urlpatterns = [
    path('patients/', patient_list),
    path('vitals/', vital_list),
    path('devices/', device_list),
]