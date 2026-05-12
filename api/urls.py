from django.urls import path, include
from . import views
from rest_framework.routers import DefaultRouter
from .views import UserManagementViewSet

router = DefaultRouter()
router.register(r'users', UserManagementViewSet)

urlpatterns = [
    # --- Authentication / Registration ---
    path('register/', views.register_user, name='register'),
    
    # --- QuickCare System Endpoints ---
    path('patients/', views.patient_list, name='patient-list'),
    path('vitals/', views.vital_list, name='vital-list'),
    path('devices/', views.device_list, name='device-list'),
    path('users/', views.system_users, name='system-users'),
    path('patients/<str:pk>/delete/', views.delete_patient, name='delete-patient'),
    path('', include(router.urls)),
]