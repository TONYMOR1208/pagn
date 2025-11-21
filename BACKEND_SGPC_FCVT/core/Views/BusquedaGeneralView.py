# ============================================================
# 🔍 SGPC-FCVT - Búsqueda Global Optimizada
# ============================================================

from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q

from ..models import Usuario, Proyecto, Publicacion, Autor

from ..Serializers.BusquedaSerializer import (
    UsuarioBusquedaSerializer,
    ProyectoBusquedaSerializer,
    PublicacionBusquedaSerializer,
    AutorBusquedaSerializer,
)


class BusquedaGeneralView(APIView):
    """
    Vista optimizada para búsquedas globales.
    Ahora también incluye autores.
    """

    def get(self, request):
        q = request.GET.get("q", "").strip()

        if not q:
            return Response({
                "usuarios": [],
                "proyectos": [],
                "publicaciones": [],
                "autores": [],
            })

        # 👤 Usuarios
        usuarios = Usuario.objects.filter(
            Q(nombres__icontains=q) |
            Q(apellidos__icontains=q) |
            Q(email__icontains=q) |
            Q(identificacion__icontains=q)
        ).select_related("facultad", "carrera")[:8]

        # 📁 Proyectos
        proyectos = Proyecto.objects.filter(
            Q(nombre__icontains=q) |
            Q(descripcion__icontains=q) |
            Q(carrera__nombre__icontains=q) |
            Q(carrera__facultad__nombre__icontains=q)
        ).select_related("carrera", "carrera__facultad")[:8]

        # 📄 Publicaciones
        publicaciones = Publicacion.objects.filter(
            Q(tipo__nombre__icontains=q) |
            Q(proyecto__nombre__icontains=q) |
            Q(usuario__nombres__icontains=q) |
            Q(usuario__apellidos__icontains=q) |
            Q(facultad__nombre__icontains=q) |
            Q(carrera__nombre__icontains=q)
        ).select_related(
            "tipo", "usuario", "proyecto", "facultad", "carrera"
        )[:8]

        # 👥 Autores
        autores = Autor.objects.filter(
            Q(nombre__icontains=q) |
            Q(apellido__icontains=q) |
            Q(correo__icontains=q) |
            Q(identificacion__icontains=q)
        )[:8]

        return Response({
            "usuarios": UsuarioBusquedaSerializer(usuarios, many=True, context={"request": request}).data,
            "proyectos": ProyectoBusquedaSerializer(proyectos, many=True).data,
            "publicaciones": PublicacionBusquedaSerializer(publicaciones, many=True).data,
            "autores": AutorBusquedaSerializer(autores, many=True).data,
        })
