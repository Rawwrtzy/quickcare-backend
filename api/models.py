from django.db import models

class Patient(models.Model):
    patient_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    sex = models.CharField(max_length=10)
    contact = models.CharField(max_length=15)
    registered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class VitalSign(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='vitals')
    temperature = models.FloatField()
    blood_pressure = models.CharField(max_length=20)
    pulse_rate = models.IntegerField()
    wight = models.FloatField()
    height = models.FloatField()
    status = models.CharField(max_length=20, default='Normal')
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Vitals for {self.patient.name}"
    
class Device(models.Model):
    name = models.CharField(max_length=100)
    device_type = models.CharField(max_length=50)
    location = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default='Online')
    last_update = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name