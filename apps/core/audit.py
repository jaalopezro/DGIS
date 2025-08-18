import logging, time
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger("audit")

class AuditLogMiddleware(MiddlewareMixin):
    def process_request(self, request):
        request._audit_start = time.time()

    def process_response(self, request, response):
        try:
            dur = time.time() - getattr(request, "_audit_start", time.time())
            rid = getattr(request, "request_id", "-")
            user = getattr(request, "user", None)
            uname = getattr(user, "username", "anon") if user and user.is_authenticated else "anon"
            logger.info("%s %s %s %s %0.3fs",
                        request.method, request.path, response.status_code, rid, dur)
            # Include user as structured field when supported by handler
            response["X-User"] = uname
        except Exception:
            pass
        return response
