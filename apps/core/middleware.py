import uuid, time
from django.utils.deprecation import MiddlewareMixin
from django.http import JsonResponse
import re

class RequestIDMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request.request_id = uuid.uuid4().hex
        request._start_time = time.time()

    def process_response(self, request, response):
        rid = getattr(request, "request_id", None)
        if rid:
            response["X-Request-ID"] = rid
        if hasattr(request, "_start_time"):
            duration = time.time() - request._start_time
            response["X-Response-Time"] = f"{duration:.3f}s"
        return response


API_PATH = re.compile(r"^/api/")

""" Security Middlewares """
class SecurityHeadersMiddleware(MiddlewareMixin):
    def process_response(self, request, response):
        response["X-Content-Type-Options"] = "nosniff"
        response["X-Frame-Options"] = "DENY"
        response["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"
        # Basic CSP (adjust if you serve docs/static from another domain)
        """TODO DESCOMENTAR EN PRODUCCIÓN""""""   if not response.has_header("Content-Security-Policy"):
            response["Content-Security-Policy"] = "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'" """
        return response

class EnforceJSONMiddleware(MiddlewareMixin):
    """
    Enforce application/json for API writes (POST/PUT/PATCH) under /api/...
    """
    def process_request(self, request):
        if API_PATH.match(request.path) and request.method in {"POST", "PUT", "PATCH"}:
            ctype = request.META.get("CONTENT_TYPE", "")
            if "application/json" not in ctype:
                return JsonResponse(
                    {"code": "unsupported_media_type", "message": "Use application/json"},
                    status=415
                )
        return None
