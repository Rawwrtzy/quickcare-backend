from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import IsAuthenticated, AllowAny, IsAdminUser
from rest_framework.response import Response
from rest_framework import status, viewsets
from django.contrib.auth.models import User
from .models import Patient, VitalSign, Device
from .serializers import PatientSerializer, VitalSignSerializer, DeviceSerializer, SystemUserSerializer

# --- AUTHENTICATION / REGISTRATION ENDPOINTS ---
@api_view(['POST'])
@permission_classes([AllowAny]) # Anyone can access the signup page
def register_user(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')
    first_name = request.data.get('first_name', '')

    # Check if user already exists to prevent database crashes
    if User.objects.filter(username=username).exists():
        return Response({"error": "Username/Email already exists"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # Create the new user in the database
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name
        )
        return Response({"message": "User created successfully!"}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


# --- PATIENT ENDPOINTS ---
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated]) # Protects the data, requires token
def patient_list(request):
    if request.method == 'GET':
        patients = Patient.objects.all().order_by('-registered_at')
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)
        
    elif request.method == 'POST':
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.models import User
from .models import Patient, VitalSign, Device
from .serializers import PatientSerializer, VitalSignSerializer, DeviceSerializer

# --- AUTHENTICATION / REGISTRATION ENDPOINTS ---
@api_view(['POST'])
@permission_classes([AllowAny])
def register_user(request):
    username = request.data.get('username')
    email = request.data.get('email')
    password = request.data.get('password')
    first_name = request.data.get('first_name', '')

    if User.objects.filter(username=username).exists():
        return Response({"error": "Username/Email already exists"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        # 🌟 NEW: Create user as inactive by default so an Admin has to approve them!
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            first_name=first_name,
            is_active=False # They will go to the "Pending Requests" tab
        )
        # If this is the very first user, make them active automatically so you can log in
        if User.objects.count() == 1:
            user.is_active = True
            user.save()

        return Response({"message": "User created successfully!"}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)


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
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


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
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# 🌟 NEW: USER MANAGEMENT ENDPOINT
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def system_users(request):
    # Sends back all users to the React frontend
    users = User.objects.all().values('id', 'username', 'email', 'first_name', 'is_active', 'date_joined')
    return Response(list(users))

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_patient(request, pk):
    try:
        # Look for the patient using their unique Patient ID (e.g., QC-1024)
        patient = Patient.objects.get(patient_id=pk)
        patient.delete()
        return Response({"message": "Patient deleted successfully"}, status=status.HTTP_204_NO_CONTENT)
    except Patient.DoesNotExist:
        return Response({"error": "Patient not found"}, status=status.HTTP_404_NOT_FOUND)
    
class UserManagementViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all().order_by('-date_joined')
    serializer_class = SystemUserSerializer
    permission_classes = [IsAdminUser] # Only Christian/Admins can access this

    @action(detail=True, methods=['patch'])
    def approve(self, request, pk=None):
        user = self.get_object()
        user.is_active = True
        user.save()
        return Response({'status': 'user approved'}, status=status.HTTP_200_OK)