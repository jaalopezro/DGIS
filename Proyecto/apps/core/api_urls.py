from django.urls import path
from .api_views import MeView  # asegúrate de tener apps/core/api_views.py

urlpatterns = [
    path('me/', MeView.as_view(), name='auth-me'),
]