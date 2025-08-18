import os
from rest_framework.pagination import PageNumberPagination

class SafePageNumberPagination(PageNumberPagination):
    """
    - Soporta ?page_size= y alias ?max=
    - Aplica tope (API_MAX_PAGE_SIZE, default 100)
    - Default (API_DEFAULT_PAGE_SIZE, default 20)
    - Valores inválidos o negativos se ajustan al rango [1, max_page_size]
    """
    page_size = int(os.getenv("API_DEFAULT_PAGE_SIZE", "20"))
    page_size_query_param = "page_size"
    max_page_size = int(os.getenv("API_MAX_PAGE_SIZE", "100"))

    def get_page_size(self, request):
        raw = request.query_params.get(self.page_size_query_param)
        if raw is None:
            raw = request.query_params.get("max")  # alias
        if raw is None:
            return self.page_size
        raw = raw.strip()
        try:
            size = int(raw)
        except Exception:
            # si viene vacío o no numérico, usa el default
            return self.page_size
        if size < 1:
            return 1
        if self.max_page_size and size > self.max_page_size:
            return self.max_page_size
        return size
