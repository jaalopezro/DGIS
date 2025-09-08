# serializers.py
from rest_framework import serializers
from .models import (
    Cn2Predio,
    Cn2PredioRef,
    CnDatosSolicitantes,
    CnDocumentos,
    CnSolicitudes,
    D2Etnia,
    DClasesolicitud,
    DCondicionsolicitante,
    DEstadosolicitud,
    DDocumentotipo,
    DOrigen,
    DTipoadjuntos,
    DTipodocumentosolicitud,
    DTiposolicitud,
)

# ---------- Catálogos ----------
class DTiposolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTiposolicitud
        fields = ("id","dispname")

class D2EtniaSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Etnia
        fields = "__all__"

class DClasesolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DClasesolicitud
        fields = ("id","dispname")

class DCondicionsolicitanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = DCondicionsolicitante
        fields = "__all__"

class DEstadosolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DEstadosolicitud
        fields = "__all__"

class DDocumentotipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DDocumentotipo
        fields = "__all__"

class DOrigenSerializer(serializers.ModelSerializer):
    class Meta:
        model = DOrigen
        fields = ("id","dispname")

class DTipodocumentosolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTipodocumentosolicitud
        fields = "__all__"

class DTipoadjuntosSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTipoadjuntos
        fields = "__all__"


# ---------- Núcleo ----------
class Cn2PredioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Predio
        fields = "__all__"

class Cn2PredioRefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2PredioRef
        fields = "__all__"

class CnSolicitudesSerializer(serializers.ModelSerializer):
    clase_solicitud  = serializers.PrimaryKeyRelatedField(queryset=DClasesolicitud.objects.all(), required=True)
    origen_radicacion = serializers.PrimaryKeyRelatedField(queryset=DOrigen.objects.all(),         required=True)
    tipo_solicitud   = serializers.PrimaryKeyRelatedField(queryset=DTiposolicitud.objects.all(),  required=True)
    class Meta:
        model = CnSolicitudes
        fields = ("solicitud",
                  "solicitud_padre", 
                  "tipo_solicitud", 
                  "clase_solicitud", 
                  "fecha_radicacion", 
                  "radicador",
                  "recurso_reposicion",
                  "origen_radicacion",)
        read_only_fields = ("solicitud",)


class CnDocumentosSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnDocumentos
        fields = "__all__"

class DatosSolicitanteCreateSerializer(serializers.ModelSerializer):
    # Mapear FKs de dominios
    tipo_documento = serializers.PrimaryKeyRelatedField(
        queryset=DDocumentotipo.objects.all(), required=False, allow_null=True
    )
    condicion_solicitante = serializers.PrimaryKeyRelatedField(
        queryset=DCondicionsolicitante.objects.all(), required=False, allow_null=True
    )

    # Campos con validación/formatos
    correo = serializers.EmailField(required=False, allow_null=True, allow_blank=True)
    autoriza_notificacion_electronica = serializers.BooleanField(required=False, allow_null=True)

    class Meta:
        model = CnDatosSolicitantes
        # No exponemos 'nro_solicitud' para escritura; lo pondremos en .create()
        exclude = ("nro_solicitud",)
        read_only_fields = ("id",)

    def create(self, validated_data):
        # La vista inyecta la instancia de CnSolicitudes en el context
        validated_data["nro_solicitud"] = self.context["solicitud"]
        return super().create(validated_data)


class DatosSolicitanteReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnDatosSolicitantes
        fields = "__all__"   # incluye id, nro_solicitud, etc.
        read_only_fields = ("id","nro_solicitud",)
