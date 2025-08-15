from rest_framework import serializers
from .models import (
    AuthGroup, AuthGroupPermissions, AuthPermission, AuthUser, AuthUserGroups, AuthUserUserPermissions,
    Cn2Caracteristicasconstruccion, Cn2Extavaluo, Cn2Interesado, Cn2Predio, Cn2PredioCopropiedad,
    Cn2PredioInformalidad, Cn2PredioRef, Cn2Terreno, Cn2Unidadconstruccion,
    CnDatosSolicitantes, CnDocumentos, CnNotificaciones, CnProcessoSolicitud, CnResoluciones, CnSolicitudes,
    D2Condicionprediotipo, D2Destinacioneconomicatipo, D2Estado, D2Etnia, D2Novedades, D2Prediotipo, D2Sexo,
    D2Tipoconstruccion, D2Tipoderecho, D2Tipodominio, D2Tipointeresado, D2Tipoplanta, D2Tipounidadconstruccion,
    D2Usos, DActividadactual, DClasesolicitud, DCondicionsolicitante, DDocumentotipo, DEstadosolicitud,
    DOrigen, DRoles, DTipoadjuntos, DTipodocumentosolicitud, DTiporesolucion, DTiposolicitud,
    DjangoAdminLog, DjangoContentType, DjangoMigrations, DjangoSession
)

# --- Diccionarios/Tablas de referencia ---

class D2CondicionprediotipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Condicionprediotipo
        fields = "__all__"

class D2DestinacioneconomicatipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Destinacioneconomicatipo
        fields = "__all__"

class D2EstadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Estado
        fields = "__all__"

class D2EtniaSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Etnia
        fields = "__all__"

class D2NovedadesSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Novedades
        fields = "__all__"

class D2PrediotipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Prediotipo
        fields = "__all__"

class D2SexoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Sexo
        fields = "__all__"

class D2TipoconstruccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Tipoconstruccion
        fields = "__all__"

class D2TipoderechoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Tipoderecho
        fields = "__all__"

class D2TipodominioSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Tipodominio
        fields = "__all__"

class D2TipointeresadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Tipointeresado
        fields = "__all__"

class D2TipoplantaSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Tipoplanta
        fields = "__all__"

class D2TipounidadconstruccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Tipounidadconstruccion
        fields = "__all__"

class D2UsosSerializer(serializers.ModelSerializer):
    class Meta:
        model = D2Usos
        fields = "__all__"

class DActividadactualSerializer(serializers.ModelSerializer):
    class Meta:
        model = DActividadactual
        fields = "__all__"

class DClasesolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DClasesolicitud
        fields = "__all__"

class DCondicionsolicitanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = DCondicionsolicitante
        fields = "__all__"

class DDocumentotipoSerializer(serializers.ModelSerializer):
    class Meta:
        model = DDocumentotipo
        fields = "__all__"

class DEstadosolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DEstadosolicitud
        fields = "__all__"

class DOrigenSerializer(serializers.ModelSerializer):
    class Meta:
        model = DOrigen
        fields = "__all__"

class DRolesSerializer(serializers.ModelSerializer):
    class Meta:
        model = DRoles
        fields = "__all__"

class DTipoadjuntosSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTipoadjuntos
        fields = "__all__"

class DTipodocumentosolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTipodocumentosolicitud
        fields = "__all__"

class DTiporesolucionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTiporesolucion
        fields = "__all__"

class DTiposolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = DTiposolicitud
        fields = "__all__"

# --- Núcleo catastral ---

class Cn2PredioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Predio
        fields = "__all__"

class Cn2TerrenoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Terreno
        fields = "__all__"

class Cn2CaracteristicasconstruccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Caracteristicasconstruccion
        fields = "__all__"

class Cn2UnidadconstruccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Unidadconstruccion
        fields = "__all__"

class Cn2ExtavaluoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Extavaluo
        fields = "__all__"

class Cn2InteresadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2Interesado
        fields = "__all__"

class Cn2PredioCopropiedadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2PredioCopropiedad
        fields = "__all__"

class Cn2PredioInformalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2PredioInformalidad
        fields = "__all__"

class Cn2PredioRefSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cn2PredioRef
        fields = "__all__"

# --- Radicación / trámites ---

class CnSolicitudesSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnSolicitudes
        fields = "__all__"

class CnDatosSolicitantesSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnDatosSolicitantes
        fields = "__all__"

class CnDocumentosSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnDocumentos
        fields = "__all__"

class CnNotificacionesSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnNotificaciones
        fields = "__all__"

class CnProcessoSolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnProcessoSolicitud
        fields = "__all__"

class CnResolucionesSerializer(serializers.ModelSerializer):
    class Meta:
        model = CnResoluciones
        fields = "__all__"

# --- Tablas de Django (normalmente NO se exponen por API pública) ---

class AuthGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthGroup
        fields = "__all__"

class AuthPermissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthPermission
        fields = "__all__"

class AuthUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthUser
        fields = "__all__"

class AuthUserGroupsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthUserGroups
        fields = "__all__"

class AuthUserUserPermissionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthUserUserPermissions
        fields = "__all__"

class AuthGroupPermissionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = AuthGroupPermissions
        fields = "__all__"

class DjangoAdminLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = DjangoAdminLog
        fields = "__all__"

class DjangoContentTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = DjangoContentType
        fields = "__all__"

class DjangoMigrationsSerializer(serializers.ModelSerializer):
    class Meta:
        model = DjangoMigrations
        fields = "__all__"

class DjangoSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = DjangoSession
        fields = "__all__"
