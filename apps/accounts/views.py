
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from .serializers import UserSerializer
from .roles import ensure_roles, ALL

class ObtainPair(TokenObtainPairView):
    def post(self, request, *args, **kwargs):
        ensure_roles()  # crea grupos si no existen
        return super().post(request, *args, **kwargs)

class Refresh(TokenRefreshView):
    pass

class MeView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response(UserSerializer(request.user).data)

class MenuView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        # Interfaz de aplicaciones por rol (REQ-FUN-008)
        role_names = set(g.name for g in request.user.groups.all())
        menu = []
        if "COORDINADOR" in role_names:
            menu += ["radicacion", "bandeja", "historial", "anular", "desistimiento", "consulta", "mutaciones"]
        if "RADICADOR" in role_names:
            menu += ["radicacion", "consulta"]
        if "EJECUTOR" in role_names:
            menu += ["bandeja", "historial", "consulta", "mutaciones"]
        return Response({"menu": sorted(set(menu))})
