# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Cn2Predio(models.Model):
    id = models.AutoField(primary_key=True)
    departamento = models.CharField(max_length=2)
    municipio = models.CharField(max_length=3)
    tiene_fmi = models.BooleanField()
    codigo_orip = models.CharField(max_length=3, blank=True, null=True)
    matricula_inmobiliaria = models.CharField(max_length=80, blank=True, null=True)
    numero_predial = models.CharField(max_length=30, blank=True, null=True)
    numero_predial_anterior = models.CharField(max_length=20, blank=True, null=True)
    codigo_homologado = models.CharField(max_length=11, blank=True, null=True)
    comienzo_vida_util_version = models.DateTimeField()
    fin_vida_util_version = models.DateTimeField(blank=True, null=True)
    area_catastral = models.FloatField(blank=True, null=True)
    area_construccion = models.FloatField(blank=True, null=True)
    area_juridica = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_predio'


class Cn2PredioRef(models.Model):
    id = models.AutoField(primary_key=True)
    nro_solicitud = models.ForeignKey('CnSolicitudes', models.DO_NOTHING, db_column='nro_solicitud', blank=True, null=True)
    id_predio_ref = models.ForeignKey(Cn2Predio, models.DO_NOTHING, db_column='id_predio_ref', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cn2_predio_ref'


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


class D2Etnia(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd2_etnia'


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


class DEstadosolicitud(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_estadosolicitud'


class DDocumentotipo(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=1000, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_documentotipo'


class DOrigen(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    descripcion = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_origen'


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

class DTiposolicitud(models.Model):
    itf_code = models.IntegerField(blank=True, null=True)
    dispname = models.CharField(max_length=100, blank=True, null=True)
    description = models.CharField(max_length=255, blank=True, null=True)
    clase_solicitud = models.CharField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'd_tiposolicitud'
