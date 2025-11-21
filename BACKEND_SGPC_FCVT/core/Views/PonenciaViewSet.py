from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..models import Ponencia
from ..Serializers.PonenciaSerializer import PonenciaRegistroSerializer


class PonenciaViewSet(viewsets.ModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    queryset = Ponencia.objects.select_related(
        "publicacion",
        "publicacion__usuario",
        "publicacion__carrera",
        "publicacion__area",
        "publicacion__subarea"
    ).order_by("-publicacion__fecha_publicacion")

    serializer_class = PonenciaRegistroSerializer

    @action(detail=False, methods=["post"], url_path="registrar")
    def registrar(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ponencia = serializer.save()

        return Response(
            {"message": "Ponencia registrada correctamente", "id": ponencia.id},
            status=status.HTTP_201_CREATED,
        )
