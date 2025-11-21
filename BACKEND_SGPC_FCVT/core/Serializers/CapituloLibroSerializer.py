from rest_framework import serializers
from django.db import transaction
from ..models import (
    CapituloLibro, Publicacion, Proyecto, Facultad, Carrera,
    Pais, Ciudad, Autor, PublicacionAutor, TipoPublicacion,
    AreaConocimiento, Subarea
)


class CapituloLibroSerializer(serializers.ModelSerializer):
    facultad = serializers.CharField(write_only=True)
    carrera = serializers.CharField(write_only=True)
    pais = serializers.CharField(write_only=True)
    ciudad = serializers.CharField(write_only=True)

    proyecto = serializers.PrimaryKeyRelatedField(queryset=Proyecto.objects.all())

    autores = serializers.ListField(write_only=True)

    # Campos reales del modelo Publicacion
    area = serializers.PrimaryKeyRelatedField(queryset=AreaConocimiento.objects.all(), write_only=True)
    subarea = serializers.PrimaryKeyRelatedField(queryset=Subarea.objects.all(), write_only=True)

    class Meta:
        model = CapituloLibro
        fields = [
            "id",
            "facultad",
            "carrera",
            "proyecto",
            "area",
            "subarea",
            "pais",
            "ciudad",
            "nombre_capitulo",
            "nombre_libro",
            "codigo_isbn",
            "editor_compilador",
            "link_capitulo",
            "autores",
        ]

    def create(self, validated_data):
        autores_data = validated_data.pop("autores")

        facultad_nombre = validated_data.pop("facultad")
        carrera_nombre = validated_data.pop("carrera")
        pais_nombre = validated_data.pop("pais")
        ciudad_nombre = validated_data.pop("ciudad")

        area = validated_data.pop("area")
        subarea = validated_data.pop("subarea")

        user = self.context["request"].user

        facultad = Facultad.objects.get(nombre__iexact=facultad_nombre)
        carrera = Carrera.objects.get(nombre__iexact=carrera_nombre, facultad=facultad)
        pais = Pais.objects.get(nombre__iexact=pais_nombre)
        ciudad = Ciudad.objects.get(nombre__iexact=ciudad_nombre, pais=pais)

        tipo, _ = TipoPublicacion.objects.get_or_create(nombre="Capítulo de Libro", usuario=None)

        with transaction.atomic():
            # Crear publicacion base
            publicacion = Publicacion.objects.create(
                proyecto=validated_data["proyecto"],
                tipo=tipo,
                usuario=user,
                facultad=facultad,
                carrera=carrera,
                area=area,
                subarea=subarea,
                pais=pais,
                ciudad=ciudad,
                fuente="Proyecto",
            )

            # Crear capitulo
            capitulo = CapituloLibro.objects.create(
                publicacion=publicacion,
                nombre_capitulo=validated_data["nombre_capitulo"],
                nombre_libro=validated_data["nombre_libro"],
                codigo_isbn=validated_data.get("codigo_isbn"),
                editor_compilador=validated_data.get("editor_compilador"),
                link_capitulo=validated_data.get("link_capitulo"),
            )

            # Registrar autores
            for autor_info in autores_data:
                autor_obj = Autor.objects.get(id=autor_info["id"])
                PublicacionAutor.objects.create(
                    publicacion=publicacion,
                    autor=autor_obj,
                    tipo_participacion=autor_info.get("tipo_participacion", "Autor")
                )

        return capitulo
