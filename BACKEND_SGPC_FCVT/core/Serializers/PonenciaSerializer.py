from rest_framework import serializers
from ..models import (
    Ponencia, Publicacion, Autor, PublicacionAutor,
    Proyecto, Carrera, Facultad, Pais, Ciudad, TipoPublicacion,
    AreaConocimiento, Subarea
)


class AutorParticipacionSerializer(serializers.Serializer):
    autor_id = serializers.IntegerField()
    tipo_participacion = serializers.ChoiceField(choices=[("Autor", "Autor"), ("Coautor", "Coautor")])


class PonenciaRegistroSerializer(serializers.ModelSerializer):
    autores = AutorParticipacionSerializer(many=True)

    carrera = serializers.PrimaryKeyRelatedField(queryset=Carrera.objects.all(), write_only=True)
    proyecto = serializers.PrimaryKeyRelatedField(queryset=Proyecto.objects.all(), write_only=True)

    area = serializers.PrimaryKeyRelatedField(queryset=AreaConocimiento.objects.all(), write_only=True)
    subarea = serializers.PrimaryKeyRelatedField(queryset=Subarea.objects.all(), write_only=True)

    pais = serializers.PrimaryKeyRelatedField(queryset=Pais.objects.all())
    ciudad = serializers.PrimaryKeyRelatedField(queryset=Ciudad.objects.all())

    class Meta:
        model = Ponencia
        fields = [
            "carrera",
            "proyecto",
            "area",
            "subarea",
            "fecha_publicacion",
            "nombre_evento",
            "nombre_ponencia",
            "pais",
            "ciudad",
            "codigo_issn_isbn",
            "archivo_pdf",
            "autores",
        ]

    def create(self, validated_data):
        autores_data = validated_data.pop("autores")
        carrera = validated_data.pop("carrera")
        proyecto = validated_data.pop("proyecto")
        area = validated_data.pop("area")
        subarea = validated_data.pop("subarea")
        pais = validated_data["pais"]
        ciudad = validated_data["ciudad"]

        usuario = self.context["request"].user
        facultad = carrera.facultad

        # Tipo de publicación Ponencia (global)
        tipo, _ = TipoPublicacion.objects.get_or_create(nombre="Ponencia", usuario=None)

        # Crear publicación base
        publicacion = Publicacion.objects.create(
            proyecto=proyecto,
            tipo=tipo,
            usuario=usuario,
            facultad=facultad,
            carrera=carrera,
            area=area,
            subarea=subarea,
            pais=pais,
            ciudad=ciudad,
            fuente="Proyecto",
            fecha_publicacion=validated_data["fecha_publicacion"],
        )

        # Crear la ponencia
        ponencia = Ponencia.objects.create(
            publicacion=publicacion,
            nombre_evento=validated_data["nombre_evento"],
            nombre_ponencia=validated_data["nombre_ponencia"],
            fecha_publicacion=validated_data["fecha_publicacion"],
            pais=pais,
            ciudad=ciudad,
            codigo_issn_isbn=validated_data.get("codigo_issn_isbn"),
            archivo_pdf=validated_data.get("archivo_pdf"),
        )

        # Registrar autores
        for autor in autores_data:
            autor_obj = Autor.objects.get(id=autor["autor_id"])
            PublicacionAutor.objects.create(
                publicacion=publicacion,
                autor=autor_obj,
                tipo_participacion=autor["tipo_participacion"],
            )

        return ponencia
