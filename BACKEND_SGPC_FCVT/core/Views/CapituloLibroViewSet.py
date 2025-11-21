# views/CapituloLibroViewSet.py
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..models import CapituloLibro
from ..Serializers.CapituloLibroSerializer import CapituloLibroSerializer


class CapituloLibroViewSet(viewsets.ModelViewSet):
    """
    API para registrar y listar capítulos de libro.
    Compatible con el formulario CapituloLibro.vue
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = CapituloLibro.objects.select_related("publicacion", "publicacion__facultad").all()
    serializer_class = CapituloLibroSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({"message": "✅ Capítulo registrado correctamente."}, status=status.HTTP_201_CREATED)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset().order_by("-id")
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)
