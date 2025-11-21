from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework.pagination import PageNumberPagination
from rest_framework.decorators import action
from ..models import (
    Facultad, Carrera, Proyecto, Pais, Ciudad,
    Autor, AreaConocimiento, Subarea
)
from ..Serializers.BaseSerializers import (
    FacultadSerializer, CarreraSerializer, ProyectoSerializer,
    PaisSerializer, CiudadSerializer, AutorSerializer,
    AreaSerializer, SubareaSerializer
)


# ======================================================
# 🔹 PAGINACIÓN GLOBAL (para autores)
# ======================================================
class AutorPagination(PageNumberPagination):
    page_size = 20
    max_page_size = 100


# ======================================================
# 🔹 FACULTADES
# ======================================================
class FacultadViewSet(viewsets.ReadOnlyModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = Facultad.objects.all().order_by("nombre")
    serializer_class = FacultadSerializer


# ======================================================
# 🔹 CARRERAS
# ======================================================
class CarreraViewSet(viewsets.ReadOnlyModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CarreraSerializer

    def get_queryset(self):
        facultad_id = self.request.query_params.get("facultad")
        queryset = Carrera.objects.select_related("facultad").all()
        if facultad_id:
            queryset = queryset.filter(facultad_id=facultad_id)
        return queryset.order_by("nombre")


# ======================================================
# 🔹 PROYECTOS (agregado soporte POST)
# ======================================================
class ProyectoViewSet(viewsets.ModelViewSet):
    """
    ViewSet que permite listar y crear proyectos.
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = ProyectoSerializer

    def get_queryset(self):
        carrera_id = self.request.query_params.get("carrera")
        queryset = Proyecto.objects.select_related("carrera", "carrera__facultad").filter(estado=True)
        if carrera_id:
            queryset = queryset.filter(carrera_id=carrera_id)
        return queryset.order_by("nombre")

    def create(self, request, *args, **kwargs):
        """
        Permite registrar un nuevo proyecto desde el frontend.
        """
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "Proyecto registrado correctamente"}, status=status.HTTP_201_CREATED)


# ======================================================
# 🔹 PAÍSES
# ======================================================
class PaisViewSet(viewsets.ReadOnlyModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = Pais.objects.all().order_by("nombre")
    serializer_class = PaisSerializer


# ======================================================
# 🔹 CIUDADES (ajuste de filtro dinámico)
# ======================================================
class CiudadViewSet(viewsets.ReadOnlyModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CiudadSerializer

    def get_queryset(self):
        pais_id = self.request.query_params.get("pais") or self.request.query_params.get("pais_id")
        queryset = Ciudad.objects.select_related("pais").all()
        if pais_id:
            queryset = queryset.filter(pais_id=pais_id)
        return queryset.order_by("nombre")


# ======================================================
# 🔹 AUTORES (con paginación y búsqueda)
# ======================================================
class AutorViewSet(viewsets.ModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = Autor.objects.all().order_by("apellido", "nombre")
    serializer_class = AutorSerializer
    pagination_class = AutorPagination

    @action(detail=False, methods=["get"])
    def buscar(self, request):
        """
        Permite buscar autores por nombre o identificación.
        Endpoint: /autores/buscar/?q=texto
        """
        q = request.query_params.get("q", "")
        autores = self.get_queryset().filter(nombre__icontains=q) | self.get_queryset().filter(apellido__icontains=q)
        page = self.paginate_queryset(autores)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(autores, many=True)
        return Response(serializer.data)


# ======================================================
# 🔹 ÁREAS Y SUBÁREAS
# ======================================================
class AreaViewSet(viewsets.ReadOnlyModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = AreaConocimiento.objects.all().order_by("nombre")
    serializer_class = AreaSerializer


class SubareaViewSet(viewsets.ReadOnlyModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = Subarea.objects.select_related("area").all().order_by("nombre")
    serializer_class = SubareaSerializer
