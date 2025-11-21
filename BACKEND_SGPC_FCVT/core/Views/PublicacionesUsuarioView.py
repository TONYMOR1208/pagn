from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..models import Publicacion
from ..Serializers.BusquedaSerializer import PublicacionBusquedaSerializer

class MisPublicacionesView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tipo = request.query_params.get("tipo")
        publicaciones = Publicacion.objects.filter(usuario=request.user)

        if tipo:
            publicaciones = publicaciones.filter(tipo__nombre__icontains=tipo)

        serializer = PublicacionBusquedaSerializer(publicaciones, many=True)
        return Response(serializer.data)
