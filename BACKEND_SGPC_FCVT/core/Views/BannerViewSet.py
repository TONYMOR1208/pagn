# core/Views/BannerViewSet.py
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from  ..models import Banner
from ..Serializers.BannerSerializer import BannerSerializer

from ..Permissions.IsAdministrador import IsAdministrador

class BannerViewSet(viewsets.ModelViewSet):
    authentication_classes = [JWTAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    queryset = Banner.objects.all().order_by("-created_at")
    serializer_class = BannerSerializer

    def get_permissions(self):
        """
        Solo administradores pueden crear, actualizar y eliminar.
        Profesores solo pueden listar banners (GET).
        """
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsAdministrador()]
        return [permissions.IsAuthenticated()]
