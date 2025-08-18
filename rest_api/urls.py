from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView
from rest_framework.permissions import AllowAny
from apps.core.health import HealthView

urlpatterns = [
    # Schema y Docs
    path("api/v1/schema/", SpectacularAPIView.as_view(permission_classes=[AllowAny]), name="schema"),
    path("api/v1/docs/",   SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),
    path("api/v1/redoc/",  SpectacularRedocView.as_view(url_name="schema"),  name="redoc"),

    # Health
    path("api/v1/health/", HealthView.as_view(), name="health"),

    # Tus apps
    path("api/v1/auth/", include("apps.accounts.urls")),
    path("api/v1/inicio/", include("apps.inicio.urls")),
    path("api/v1/radicacion/", include("apps.radicacion.urls")),
]
