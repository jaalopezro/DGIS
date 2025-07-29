# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.BooleanField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254)
    is_staff = models.BooleanField()
    is_active = models.BooleanField()
    date_joined = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Cn2Caracteristicasconstruccion(models.Model):
    id = models.BigAutoField(primary_key=True)
    identificador = models.CharField(max_length=20)
    tipo_construccion = models.ForeignKey('D2Tipoconstruccion', models.DO_NOTHING, db_column='tipo_construccion', blank=True, null=True)
    tipo_dominio = models.ForeignKey('D2Tipodominio', models.DO_NOTHING, db_column='tipo_dominio', blank=True, null=True)
    tipo_unidad_construccion = models.ForeignKey('D2Tipounidadconstruccion', models.DO_NOTHING, db_column='tipo_unidad_construccion')
    tipo_planta = models.ForeignKey('D2Tipoplanta', models.DO_NOTHING, db_column='tipo_planta')
    uso = models.ForeignKey('D2Usos', models.DO_NOTHING, db_column='uso', blank=True, null=True)
    anio_construccion = models.IntegerField(blank=True, null=True)
    avaluo_unidad_construccion = models.DecimalField(max_digits=16, decimal_places=1, blank=True, null=True)
    area_construida = models.DecimalField(max_digits=15, decimal_places=1)
    area_privada_construida = models.DecimalField(max_digits=15, decimal_places=1, blank=True, null=True)
    observaciones = models.TextField(blank=True, null=True)
    comienzo_vida_util_version = models.DateTimeField()
    fin_vida_util_version = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_caracteristicasconstruccion'


class Cn2Extavaluo(models.Model):
    vigencia = models.DateField()
    valor_comercial = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    avaluo_catastral = models.DecimalField(max_digits=18, decimal_places=2)
    valor_comercial_terreno = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    avaluo_catastral_terreno = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    valor_comercial_construccion = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    valor_catastral_construccion = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    avaluo_catastral_construccion_convencional = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    avaluo_catastral_construccion_no_convencional = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    autoestimacion = models.BooleanField()
    valor_terreno_privado = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    valor_terreno_comun = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    valor_construccion_privada = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    valor_construccion_comun = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    valor_total_avaluo_vigencia = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    justificacion_avaluo = models.CharField(max_length=600, blank=True, null=True)
    nota_avaluo = models.CharField(max_length=600, blank=True, null=True)
    etiqueta = models.ForeignKey('Cn2Predio', models.DO_NOTHING, db_column='etiqueta', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_extavaluo'


class Cn2Interesado(models.Model):
    id = models.BigAutoField(primary_key=True)
    tipo = models.ForeignKey('D2Tipointeresado', models.DO_NOTHING, db_column='tipo')
    tipo_documento = models.ForeignKey('DDocumentotipo', models.DO_NOTHING, db_column='tipo_documento')
    documento_identidad = models.CharField(max_length=50)
    primer_nombre = models.CharField(max_length=100, blank=True, null=True)
    segundo_nombre = models.CharField(max_length=100, blank=True, null=True)
    primer_apellido = models.CharField(max_length=100, blank=True, null=True)
    segundo_apellido = models.CharField(max_length=100, blank=True, null=True)
    sexo = models.ForeignKey('D2Sexo', models.DO_NOTHING, db_column='sexo', blank=True, null=True)
    etiqueta = models.ForeignKey('Cn2Predio', models.DO_NOTHING, db_column='etiqueta', blank=True, null=True)
    grupo_etnico = models.ForeignKey('D2Etnia', models.DO_NOTHING, db_column='grupo_etnico', blank=True, null=True)
    razon_social = models.CharField(max_length=255, blank=True, null=True)
    estado = models.ForeignKey('D2Estado', models.DO_NOTHING, db_column='estado', blank=True, null=True)
    nombre = models.CharField(max_length=255, blank=True, null=True)
    comienzo_vida_util_version = models.DateTimeField()
    fin_vida_util_version = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_interesado'


class Cn2Predio(models.Model):
    departamento = models.CharField(max_length=2)
    municipio = models.CharField(max_length=3)
    tiene_fmi = models.BooleanField()
    codigo_orip = models.CharField(max_length=3, blank=True, null=True)
    matricula_inmobiliaria = models.CharField(max_length=80, blank=True, null=True)
    numero_predial = models.CharField(max_length=30, blank=True, null=True)
    numero_predial_anterior = models.CharField(max_length=20, blank=True, null=True)
    codigo_homologado = models.CharField(max_length=11, blank=True, null=True)
    tipo = models.ForeignKey('D2Prediotipo', models.DO_NOTHING, db_column='tipo')
    derecho = models.ForeignKey('D2Tipoderecho', models.DO_NOTHING, db_column='derecho')
    novedad = models.ForeignKey('D2Novedades', models.DO_NOTHING, db_column='novedad')
    condicion_predio = models.ForeignKey('D2Condicionprediotipo', models.DO_NOTHING, db_column='condicion_predio')
    destinacion_economica = models.ForeignKey('D2Destinacioneconomicatipo', models.DO_NOTHING, db_column='destinacion_economica')
    comienzo_vida_util_version = models.DateTimeField()
    fin_vida_util_version = models.DateTimeField(blank=True, null=True)
    area_catastral = models.FloatField(blank=True, null=True)
    area_construccion = models.FloatField(blank=True, null=True)
    area_juridica = models.FloatField(blank=True, null=True)
    estado = models.ForeignKey('D2Estado', models.DO_NOTHING, db_column='estado', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_predio'


class Cn2PredioCopropiedad(models.Model):
    id = models.BigAutoField(primary_key=True)
    unidad_predial = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='unidad_predial')
    matriz = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='matriz', related_name='cn2prediocopropiedad_matriz_set')
    coeficiente = models.DecimalField(max_digits=11, decimal_places=10, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_predio_copropiedad'


class Cn2PredioInformalidad(models.Model):
    id = models.BigAutoField(primary_key=True)
    lc_predio_formal = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='lc_predio_formal')
    lc_predio_informal = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='lc_predio_informal', related_name='cn2predioinformalidad_lc_predio_informal_set')

    class Meta:
        managed = False
        db_table = 'cn2_predio_informalidad'


class Cn2PredioRef(models.Model):
    nro_solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, db_column='nro_solicitud', blank=True, null=True)
    id_predio_ref = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='id_predio_ref', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_predio_ref'


class Cn2Terreno(models.Model):
    id = models.BigAutoField(primary_key=True)
    area = models.DecimalField(max_digits=15, decimal_places=1)
    estado = models.ForeignKey('D2Estado', models.DO_NOTHING, db_column='estado', blank=True, null=True)
    geometria = models.TextField(blank=True, null=True)  # This field type is a guess.
    etiqueta = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='etiqueta')
    comienzo_vida_util_version = models.DateTimeField()
    fin_vida_util_version = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_terreno'


class Cn2Unidadconstruccion(models.Model):
    id = models.BigAutoField(primary_key=True)
    planta_ubicacion = models.IntegerField()
    area_construida = models.DecimalField(max_digits=15, decimal_places=1)
    estado = models.ForeignKey('D2Estado', models.DO_NOTHING, db_column='estado', blank=True, null=True)
    geometria = models.TextField(blank=True, null=True)  # This field type is a guess.
    lc_caracteristicasunidadconstruccion = models.ForeignKey(Cn2Caracteristicasconstruccion, models.DO_NOTHING, db_column='lc_caracteristicasunidadconstruccion')
    etiqueta = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='etiqueta')
    comienzo_vida_util_version = models.DateTimeField()
    fin_vida_util_version = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_unidadconstruccion'


class CnDatosSolicitantes(models.Model):
    nro_solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, db_column='nro_solicitud')
    primer_nombre = models.CharField(max_length=100)
    segundo_nombre = models.CharField(max_length=100, blank=True, null=True)
    primer_apellido = models.CharField(max_length=100)
    segundo_apellido = models.CharField(max_length=100, blank=True, null=True)
    correo = models.CharField(max_length=255, blank=True, null=True)
    tipo_documento = models.ForeignKey('DDocumentotipo', models.DO_NOTHING, db_column='tipo_documento', blank=True, null=True)
    documento = models.IntegerField(blank=True, null=True)
    direccion = models.CharField(max_length=255, blank=True, null=True)
    adjunta_documentos = models.BooleanField(blank=True, null=True)
    autoriza_notificacion_electronica = models.BooleanField(blank=True, null=True)
    celular = models.CharField(max_length=20, blank=True, null=True)
    celular_2 = models.CharField(max_length=20, blank=True, null=True)
    condicion_solicitante = models.ForeignKey('DCondicionsolicitante', models.DO_NOTHING, db_column='condicion_solicitante', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn_datos_solicitantes'


class CnDocumentos(models.Model):
    nro_solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, db_column='nro_solicitud')
    tipo_adjunto = models.ForeignKey('DTipoadjuntos', models.DO_NOTHING, db_column='tipo_adjunto', blank=True, null=True)
    link = models.CharField(max_length=1000, blank=True, null=True)
    fecha_documento = models.DateField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn_documentos'


class CnNotificaciones(models.Model):
    resolucion = models.ForeignKey('CnResoluciones', models.DO_NOTHING, db_column='resolucion', blank=True, null=True)
    notification_electronica = models.BooleanField(blank=True, null=True)
    fecha_notificacion_electronica = models.DateField(blank=True, null=True)
    notificacion_personal = models.BooleanField(blank=True, null=True)
    fecha_notificacion_personal = models.DateField(blank=True, null=True)
    notification_aviso = models.BooleanField(blank=True, null=True)
    fecha_notificacion_aviso = models.DateField(blank=True, null=True)
    fecha_recurso_reposicion = models.DateField(blank=True, null=True)
    renuncia_terminos = models.BooleanField(blank=True, null=True)
    fecha_renuncia_terminos = models.DateField(blank=True, null=True)
    solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn_notificaciones'


class CnProcessoSolicitud(models.Model):
    nro_solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, db_column='nro_solicitud')
    actividad = models.ForeignKey('DActividadactual', models.DO_NOTHING, db_column='actividad', blank=True, null=True)
    fecha_inicio = models.DateField(blank=True, null=True)
    fecha_fin = models.DateField(blank=True, null=True)
    responsable = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn_processo_solicitud'


class CnResoluciones(models.Model):
    nro_solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, db_column='nro_solicitud', blank=True, null=True)
    fecha_resolucion = models.DateField(blank=True, null=True)
    tipo_resolucion = models.ForeignKey('DTiporesolucion', models.DO_NOTHING, db_column='tipo_resolucion', blank=True, null=True)
    nro_resolucion = models.IntegerField(blank=True, null=True)
    link = models.CharField(max_length=300, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn_resoluciones'


class CnSolicitudes(models.Model):
    solicitud = models.AutoField(primary_key=True)
    solicitud_padre = models.IntegerField(blank=True, null=True)
    tipo_solicitud = models.ForeignKey('DTiposolicitud', models.DO_NOTHING, db_column='tipo_solicitud', blank=True, null=True)
    clase_solicitud = models.ForeignKey('DClasesolicitud', models.DO_NOTHING, db_column='clase_solicitud', blank=True, null=True)
    estado = models.ForeignKey('DEstadosolicitud', models.DO_NOTHING, db_column='estado', blank=True, null=True)
    fecha_radicacion = models.DateField(blank=True, null=True)
    fin_solicitud = models.DateField(blank=True, null=True)
    aprobado_calidad = models.BooleanField(blank=True, null=True)
    radicador = models.IntegerField(blank=True, null=True)
    recurso_reposicion = models.BooleanField(blank=True, null=True)
    origen_radicacion = models.ForeignKey('DOrigen', models.DO_NOTHING, db_column='origen_radicacion', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn_solicitudes'


class D2Condicionprediotipo(models.Model):
    id = models.BigAutoField(primary_key=True)
    itfcode = models.IntegerField()
    dispname = models.CharField(max_length=250, blank=True, null=True)
    description = models.CharField(max_length=1024, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_condicionprediotipo'


class D2Destinacioneconomicatipo(models.Model):
    id = models.BigAutoField(primary_key=True)
    itfcode = models.IntegerField()
    dispname = models.CharField(max_length=250, blank=True, null=True)
    description = models.CharField(max_length=1024, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_destinacioneconomicatipo'


class D2Estado(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_estado'


class D2Etnia(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_etnia'


class D2Novedades(models.Model):
    id = models.BigAutoField(primary_key=True)
    itfcode = models.IntegerField()
    dispname = models.CharField(max_length=250, blank=True, null=True)
    description = models.CharField(max_length=1024, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_novedades'


class D2Prediotipo(models.Model):
    id = models.BigAutoField(primary_key=True)
    itfcode = models.IntegerField()
    dispname = models.CharField(max_length=250, blank=True, null=True)
    description = models.CharField(max_length=1024, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_prediotipo'


class D2Sexo(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_sexo'


class D2Tipoconstruccion(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_tipoconstruccion'


class D2Tipoderecho(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_tipoderecho'


class D2Tipodominio(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_tipodominio'


class D2Tipointeresado(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_tipointeresado'


class D2Tipoplanta(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_tipoplanta'


class D2Tipounidadconstruccion(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_tipounidadconstruccion'


class D2Usos(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_usos'


class DActividadactual(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_actividadactual'


class DClasesolicitud(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_clasesolicitud'


class DCondicionsolicitante(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_condicionsolicitante'


class DDocumentotipo(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_documentotipo'


class DEstadosolicitud(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_estadosolicitud'


class DOrigen(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_origen'


class DRoles(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_roles'


class DTipoadjuntos(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(blank=True, null=True)
    tipoarchivo = models.ForeignKey('DTipodocumentosolicitud', models.DO_NOTHING, db_column='tipoarchivo', blank=True, null=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_tipoadjuntos'


class DTipodocumentosolicitud(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(blank=True, null=True)
    descripcion = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_tipodocumentosolicitud'


class DTiporesolucion(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_tiporesolucion'


class DTiposolicitud(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)
    clase_solicitud = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_tiposolicitud'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.SmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'
