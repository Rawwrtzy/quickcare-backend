from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Patient, VitalSign, Device
from .serializers import PatientSerializer, VitalSignSerializer, DeviceSerializer

# --- PATIENT ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def patient_list(request):
    if request.method == 'GET':
        patients = Patient.objects.all().order_by('-registered_at')
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)
        
    elif request.method == 'POST':
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


# --- VITAL SIGNS ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def vital_list(request):
    if request.method == 'GET':
        vitals = VitalSign.objects.all().order_by('-recorded_at')
        serializer = VitalSignSerializer(vitals, many=True)
        return Response(serializer.data)
        
    elif request.method == 'POST':
        serializer = VitalSignSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)


# --- DEVICE ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def device_list(request):
    if request.method == 'GET':
        devices = Device.objects.all()
        serializer = DeviceSerializer(devices, many=True)
        return Response(serializer.data)
        
    elif request.method == 'POST':
        serializer = DeviceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors)