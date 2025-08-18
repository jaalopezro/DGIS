from rest_framework import serializers
from apps.core.strict import StrictSerializerMixin

""" TODO dividir en carpetas """

class RadicarInput(StrictSerializerMixin, serializers.Serializer):
    # Define lo que aceptamos para radicar 
    tipo_solicitud = serializers.IntegerField()
    clase_solicitud = serializers.IntegerField(required=False, allow_null=True)
    predio_id = serializers.IntegerField()
    # TODO completar

class AnularInput(StrictSerializerMixin, serializers.Serializer):
    motivo = serializers.CharField(allow_blank=True, default="")
    link = serializers.CharField(required=False, allow_null=True, allow_blank=True)

class DesistirInput(StrictSerializerMixin, serializers.Serializer):
    motivo = serializers.CharField(allow_blank=True, default="")
    link = serializers.CharField(required=False, allow_null=True, allow_blank=True)

class AsignarInput(StrictSerializerMixin, serializers.Serializer):
    solicitud = serializers.IntegerField()
    responsable = serializers.IntegerField()
    actividad = serializers.IntegerField(required=False, allow_null=True)

class MutacionInput(StrictSerializerMixin, serializers.Serializer):
    numero = serializers.IntegerField(min_value=1)
    payload = serializers.DictField(required=False, default=dict)
