from django.db import connections
from django.http import JsonResponse
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from django.conf import settings
from rest_framework.response import Response

class HealthView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        checks = {}
        # default DB
        try:
            with connections["default"].cursor() as cur:
                cur.execute("SELECT 1;")
            checks["default_db"] = "ok"
        except Exception as e:
            checks["default_db"] = f"error: {e}"

        # external DB (if configured)
        if "external" in connections.databases:
            try:
                with connections["external"].cursor() as cur:
                    cur.execute("SELECT 1;")
                checks["external_db"] = "ok"
            except Exception as e:
                checks["external_db"] = f"error: {e}"

        status = 200 if all(v == "ok" for v in checks.values()) else 503
        return JsonResponse({"status": "ok" if status == 200 else "degraded", "checks": checks}, status=status)
    
    def get(self, request):
        mode = "DEVELOPMENT" if settings.DEBUG else "PRODUCTION"
        return Response({
            "status": "ok",
            "mode": mode
        })
