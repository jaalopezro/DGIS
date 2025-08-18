from rest_framework.exceptions import ValidationError
from rest_framework import serializers

class StrictParamsMixin:
    """
    Rechaza cualquier query param que no esté en `allowed_query_params`.
    Suma automáticamente los comunes de DRF (?page, ?page_size, ?max, ?ordering, ?search).
    """
    COMMON_PARAMS = {"page", "page_size", "max", "ordering", "search"}
    allowed_query_params: set[str] | None = None
    include_common_params: bool = True

    def initial(self, request, *args, **kwargs):
        super().initial(request, *args, **kwargs)
        if self.allowed_query_params is None:
            return  # no aplica restricción en esta vista
        allowed = set(self.allowed_query_params)
        if self.include_common_params:
            allowed |= self.COMMON_PARAMS
        unknown = set(request.query_params.keys()) - allowed
        if unknown:
            raise ValidationError({
                "detail": "Parámetros no permitidos",
                "forbidden_params": sorted(unknown)
            })

class StrictSerializerMixin:
    """
    Hace que el serializer falle si recibe campos no definidos.
    """
    def to_internal_value(self, data):
        unknown = set(data.keys()) - set(self.fields.keys())
        if unknown:
            raise serializers.ValidationError({
                "detail": "Campos no permitidos en el cuerpo",
                "forbidden_fields": sorted(unknown)
            })
        return super().to_internal_value(data)
