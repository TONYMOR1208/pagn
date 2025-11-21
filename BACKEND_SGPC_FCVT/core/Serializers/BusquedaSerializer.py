# ============================================================
# 🎯 SGPC-FCVT - Serializers de Búsqueda Global
# ============================================================
# Este archivo contiene serializers simplificados para optimizar
# las respuestas del endpoint /api/busqueda/?q=texto.
# Devuelven solo los campos relevantes para mostrar en la interfaz.
# ============================================================

from rest_framework import serializers
from ..models import Usuario
from ..models import Proyecto
from  ..models import Publicacion
from ..models import Autor


# ============================================================
# 👤 USUARIOS
# ============================================================
class UsuarioBusquedaSerializer(serializers.ModelSerializer):
    facultad = serializers.CharField(source="facultad.nombre", read_only=True)
    carrera = serializers.CharField(source="carrera.nombre", read_only=True)
    avatar_url = serializers.SerializerMethodField()

    class Meta:
        model = Usuario
        fields = ["id", "nombres", "apellidos", "email", "rol", "facultad", "carrera", "avatar_url"]

    def get_avatar_url(self, obj):
        request = self.context.get("request")
        if obj.avatar and hasattr(obj.avatar, "url"):
            return request.build_absolute_uri(obj.avatar.url)
        return None


# ============================================================
# 📁 PROYECTOS
# ============================================================
class ProyectoBusquedaSerializer(serializers.ModelSerializer):
    carrera = serializers.CharField(source="carrera.nombre", read_only=True)
    facultad = serializers.CharField(source="carrera.facultad.nombre", read_only=True)

    class Meta:
        model = Proyecto
        fields = ["id", "nombre", "descripcion", "carrera", "facultad"]


# ============================================================
# 📄 PUBLICACIONES
# ============================================================
class PublicacionBusquedaSerializer(serializers.ModelSerializer):
    tipo = serializers.CharField(source="tipo.nombre", read_only=True)
    proyecto = serializers.CharField(source="proyecto.nombre", read_only=True)
    autor = serializers.CharField(source="usuario.nombres", read_only=True)
    facultad = serializers.CharField(source="facultad.nombre", read_only=True)
    carrera = serializers.CharField(source="carrera.nombre", read_only=True)

    class Meta:
        model = Publicacion
        fields = [
            "id",
            "tipo",
            "proyecto",
            "autor",
            "facultad",
            "carrera",
            "fecha_publicacion",
        ]
# ============================================================
# 👥 AUTORES
# ============================================================
class AutorBusquedaSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.SerializerMethodField()

    class Meta:
        model = Autor
        fields = ["id", "nombre", "apellido", "correo", "nombre_completo"]

    def get_nombre_completo(self, obj):
        return f"{obj.nombre} {obj.apellido}"
