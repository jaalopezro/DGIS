# apps/core/api_views.py
from rest_framework import viewsets, permissions, filters
from .models import Cn2Predio, CnSolicitudes, Cn2Unidadconstruccion  # importa los modelos que quieras exponer
from .serializers import (
    Cn2PredioSerializer,
    CnSolicitudesSerializer,
    Cn2UnidadconstruccionSerializer,
)

