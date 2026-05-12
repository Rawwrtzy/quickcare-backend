from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    # The default Django admin panel
    path('admin/', admin.site.urls),
    
    # Routes all traffic starting with /api/ to your api/urls.py file
    path('api/', include('api.urls')), 
    
    # The exact endpoint your React app hits to generate a secure login token
    path('api-token-auth/', obtain_auth_token, name='api_token_auth'),
]