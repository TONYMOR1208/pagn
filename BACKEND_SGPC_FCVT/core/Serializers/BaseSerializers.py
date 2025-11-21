from rest_framework import serializers
from ..models import Proyecto, Pais, Ciudad, Autor, AreaConocimiento, Subarea, Carrera, Facultad


# ======================================================
# 🔹 FACULTADES
# ======================================================
class FacultadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Facultad
        fields = ["id", "nombre", "siglas", "descripcion"]


# ======================================================
# 🔹 CARRERAS
# ======================================================
class CarreraSerializer(serializers.ModelSerializer):
    facultad_nombre = serializers.CharField(source="facultad.nombre", read_only=True)

    class Meta:
        model = Carrera
        fields = ["id", "nombre", "facultad", "facultad_nombre"]


# ======================================================
# 🔹 PROYECTOS
# ======================================================
class ProyectoSerializer(serializers.ModelSerializer):
    carrera_nombre = serializers.CharField(source="carrera.nombre", read_only=True)
    facultad_nombre = serializers.CharField(source="carrera.facultad.nombre", read_only=True)

    class Meta:
        model = Proyecto
        fields = [
            "id", "nombre", "descripcion", "estado", "fecha_creacion",
            "carrera", "carrera_nombre", "facultad_nombre"
        ]


# ======================================================
# 🔹 PAÍSES Y CIUDADES
# ======================================================
class PaisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pais
        fields = ["id", "nombre"]


class CiudadSerializer(serializers.ModelSerializer):
    pais_nombre = serializers.CharField(source="pais.nombre", read_only=True)

    class Meta:
        model = Ciudad
        fields = ["id", "nombre", "pais", "pais_nombre"]

class AutorSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.SerializerMethodField()

    class Meta:
        model = Autor
        fields = [
            "id",
            "identificacion",
            "nombre",
            "apellido",
            "correo",
            "nombre_completo",
        ]

    def get_nombre_completo(self, obj):
        return f"{obj.nombre} {obj.apellido}"

    def validate_correo(self, value):
        """
        Evita duplicados al crear o actualizar.
        """
        if self.instance and self.instance.correo == value:
            return value
        if Autor.objects.filter(correo=value).exists():
            raise serializers.ValidationError("Ya existe un autor con este correo.")
        return value

# ======================================================
# 🔹 ÁREAS Y SUBÁREAS
# ======================================================
class AreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = AreaConocimiento
        fields = ["id", "nombre"]


class SubareaSerializer(serializers.ModelSerializer):
    area_nombre = serializers.CharField(source="area.nombre", read_only=True)

    class Meta:
        model = Subarea
        fields = ["id", "nombre", "area", "area_nombre"]
