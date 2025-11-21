from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from rest_framework_simplejwt.authentication import JWTAuthentication
from ..Serializers.ArticuloSerializer import ArticuloRegistroSerializer


class ArticuloRegistroView(APIView):
    """
    Registra un nuevo artículo de alto impacto o regional.
    Autenticación: JWT mediante encabezado Authorization.
    """
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        serializer = ArticuloRegistroSerializer(data=request.data, context={"request": request})
        if serializer.is_valid():
            articulo = serializer.save()
            return Response({
                "message": "✅ Artículo registrado correctamente",
                "articulo": {
                    "id": articulo.id,
                    "nombre_articulo": articulo.nombre_articulo,
                    "publicacion_id": articulo.publicacion.id
                }
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
