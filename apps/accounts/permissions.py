
from rest_framework.permissions import BasePermission
from .roles import RADICADOR, COORDINADOR, EJECUTOR, CALIDAD

def _in_group(user, group_name: str) -> bool:
    return user and user.is_authenticated and user.groups.filter(name=group_name).exists()

class IsRadicador(BasePermission):
    def has_permission(self, request, view):
        return _in_group(request.user, RADICADOR) or _in_group(request.user, COORDINADOR)

class IsCoordinador(BasePermission):
    def has_permission(self, request, view):
        return _in_group(request.user, COORDINADOR)

class IsEjecutor(BasePermission):
    def has_permission(self, request, view):
        return _in_group(request.user, EJECUTOR) or _in_group(request.user, COORDINADOR)

class IsCalidad(BasePermission):
    def has_permission(self, request, view):
        return _in_group(request.user, CALIDAD) or _in_group(request.user, CALIDAD)
