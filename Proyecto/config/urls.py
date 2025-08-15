from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


router = routers.DefaultRouter()

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Autenticación
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  
    path('login/refresh/', TokenRefreshView.as_view(), name='token_refresh'), 


    
    # # App inicio (protegida)
    # path('inicio/', include('apps.inicio.urls')),
    # path('visor/', include('apps.visor.urls')),
    
]

