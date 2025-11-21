# core/Serializers/BannerSerializer.py
from rest_framework import serializers
from ..models import Banner

class BannerSerializer(serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = Banner
        fields = ["id", "title", "image", "image_url", "created_at", "updated_at"]

    def get_image_url(self, obj):
        """Devuelve la URL absoluta de la imagen para el frontend."""
        request = self.context.get("request")
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None
