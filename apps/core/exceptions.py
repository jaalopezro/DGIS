# apps/core/exceptions.py
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import (
    ValidationError, AuthenticationFailed, NotAuthenticated,
    PermissionDenied, NotFound, Throttled
)
from django.conf import settings

def custom_exception_handler(exc, context):

    resp = exception_handler(exc, context)

    # request_id si lo agrega tu middleware
    request = context.get("request")
    request_id = getattr(request, "request_id", None) or (request and request.META.get("HTTP_X_REQUEST_ID"))


    if resp is None:
        payload = {
            "code": "server_error",
            "message": "Unexpected error.",
        }
        if request_id:
            payload["request_id"] = request_id
        # opcional: en DEBUG agrega detalles
        if getattr(settings, "DEBUG", False):
            payload["detail"] = str(exc)
        return Response(payload, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    # Normalizar códigos conocidos
    code = "error"
    if isinstance(exc, (ValidationError,)):
        code = "validation_error"
    elif isinstance(exc, (AuthenticationFailed, NotAuthenticated)):
        code = "not_authenticated"
    elif isinstance(exc, PermissionDenied):
        code = "forbidden"
    elif isinstance(exc, NotFound):
        code = "not_found"
    elif isinstance(exc, Throttled):
        code = "throttled"

    payload = {
        "code": code,
        "message": resp.data if isinstance(resp.data, str) else "See 'details'",
        "details": resp.data,
    }
    if request_id:
        payload["request_id"] = request_id
    if isinstance(exc, Throttled):
        payload["retry_after"] = getattr(exc, "wait", None)

    return Response(payload, status=resp.status_code)
