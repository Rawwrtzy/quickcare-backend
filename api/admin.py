from django.contrib import admin
from .models import Patient, VitalSign, Device

admin.site.register(Patient)
admin.site.register(VitalSign)
admin.site.register(Device)
