from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken import views

urlpatterns = [
    # Fixed: Changed 'admin_urls' to 'urls'
    path('admin/', admin.site.urls), 
    
    path('api/', include('api.urls')),
    
    # This is the endpoint for your React login
    path('api-token-auth/', views.obtain_auth_token, name='api_token_auth'), 
]