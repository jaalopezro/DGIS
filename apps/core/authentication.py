import os
from typing import Tuple, Optional
from django.contrib.auth.models import AnonymousUser, User
from rest_framework import authentication, exceptions
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.request import Request

class CustomJWTAuthentication(JWTAuthentication):
    """
    Wraps SimpleJWT to enforce optional ISS/AUD constraints via env:
    - JWT_EXPECTED_ISS
    - JWT_EXPECTED_AUD (comma separated allowed audience values)
    """
    def get_user(self, validated_token):
        # Optional claims enforcement
        iss = os.environ.get("JWT_EXPECTED_ISS")
        aud_env = os.environ.get("JWT_EXPECTED_AUD")
        if iss and validated_token.get("iss") != iss:
            raise exceptions.AuthenticationFailed("Invalid token issuer", code="invalid_token")
        if aud_env:
            allowed = {v.strip() for v in aud_env.split(",") if v.strip()}
            aud_claim = validated_token.get("aud")
            if isinstance(aud_claim, (list, tuple, set)):
                ok = any(a in allowed for a in aud_claim)
            else:
                ok = aud_claim in allowed
            if not ok:
                raise exceptions.AuthenticationFailed("Invalid token audience", code="invalid_token")
        return super().get_user(validated_token)

class APIKeyAuthentication(authentication.BaseAuthentication):
    """
    Simple header API key for service-to-service calls.
    - Header: X-API-Key: <token>
    - Env: SERVICE_API_KEY=<token>
    Returns an AnonymousUser but marks `auth` so views can allow it via IsService permission.
    """
    keyword = "X-API-Key"

    def authenticate(self, request: Request) -> Optional[Tuple[AnonymousUser, str]]:
        key = request.headers.get(self.keyword)
        expected = os.environ.get("SERVICE_API_KEY")
        if not key or not expected:
            return None
        if key != expected:
            raise exceptions.AuthenticationFailed("Invalid API key")
        return (AnonymousUser(), "service")

from rest_framework.permissions import BasePermission
class IsService(BasePermission):
    """
    Allows access if request was authenticated by APIKeyAuthentication.
    Combine in views: permission_classes = [IsService | IsAuthenticated]
    """
    def has_permission(self, request, view):
        return request.auth == "service"
