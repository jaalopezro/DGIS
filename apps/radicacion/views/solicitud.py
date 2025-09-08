# views.py
from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db import transaction
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.permissions import AllowAny
from ..models import (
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
    DTiposolicitud,)
from ..serializers import (CnSolicitudesSerializer,DatosSolicitanteCreateSerializer,DatosSolicitanteReadSerializer,Cn2PredioSerializer,)

class SolicitudViewSet(viewsets.ModelViewSet):
    queryset = CnSolicitudes.objects.all().order_by("-solicitud")
    serializer_class = CnSolicitudesSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        #esta pendiente el recurso de reposicion para poner el padre
        serializer.is_valid(raise_exception=True)
        solicitud = serializer.save()  # aquí Postgres pone el consecutivo
        headers = self.get_success_headers(serializer.data)
        return Response(
            CnSolicitudesSerializer(solicitud).data,
            status=status.HTTP_201_CREATED,
            headers=headers,
        )
    
    
    @action (detail= True, methods=['post'], url_path="datos-solicitante")
    def datos_solicitante(self, request, pk=None):
        solicitud = get_object_or_404(CnSolicitudes, pk=pk)
        predios_ids = request.data.get("predios") 
        if not isinstance(predios_ids, list):
            predios_ids = []  

        single_predio_id = request.data.get("id_predio_ref")
        if single_predio_id:
            predios_ids = [single_predio_id] + predios_ids

        with transaction.atomic():
            # 1) crear solicitante
            ser = DatosSolicitanteCreateSerializer(data=request.data, context={"solicitud": solicitud})
            ser.is_valid(raise_exception=True)
            solicitante = ser.save()

            # 2) crear refs de predio para esta solicitud (si llegaron)
            created_refs = []
            for pid in predios_ids:
                # valida que exista el predio
                predio = get_object_or_404(Cn2Predio, pk=pid)
                # evita duplicados (una misma solicitud y mismo predio)
                ref, _created = Cn2PredioRef.objects.get_or_create(
                    nro_solicitud=solicitud,
                    id_predio_ref=predio,
                )
                created_refs.append(ref.id if hasattr(ref, "id") else pid)

        return Response(
            {
                "solicitante": DatosSolicitanteReadSerializer(solicitante).data,
                "predios_vinculados": created_refs,  # ids de las refs creadas (o los pid si tu tabla no tiene id)
            },
            status=status.HTTP_201_CREATED,
        )
    
    @action (detail= True, methods=['post'], url_path="documentos")
    def documentos(self, request, pk=None):
        solicitud = get_object_or_404(CnSolicitudes, pk=pk)
        files = request.FILES.getlist("files")
        tipo_adjunto_id = request.data.get("tipo_adjunto")
        fecha_documento = request.data.get("fecha_documento")

        if not files:
            return Response(
                {"detail": "No se enviaron archivos."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        tipo_adjunto = None
        if tipo_adjunto_id:
            tipo_adjunto = get_object_or_404(DTipoadjuntos, pk=tipo_adjunto_id)

        created_docs = []
        for file in files:
            link = f"uploads/{file.name}"  
            doc = CnDocumentos.objects.create(
                nro_solicitud=solicitud,
                tipo_adjunto=tipo_adjunto,
                link=link,
                fecha_documento=fecha_documento,
            )
            created_docs.append(doc.id if hasattr(doc, "id") else link)

        return Response(
            {"documentos_creados": created_docs},
            status=status.HTTP_201_CREATED,
        )