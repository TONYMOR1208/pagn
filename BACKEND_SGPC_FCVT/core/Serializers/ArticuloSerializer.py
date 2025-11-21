from rest_framework import serializers
from django.db import transaction
from ..models import (
    Publicacion, Articulo, Autor, PublicacionAutor,
    Proyecto, Facultad, Carrera, Pais, Ciudad, TipoPublicacion
)


# ======================================================
# 🔹 SERIALIZER DE AUTORES (reutilizable)
# ======================================================
class PublicacionAutorSerializer(serializers.ModelSerializer):
    autor_id = serializers.PrimaryKeyRelatedField(
        queryset=Autor.objects.all(),
        source="autor",
        write_only=True
    )
    autor_nombre = serializers.CharField(source="autor.__str__", read_only=True)

    class Meta:
        model = PublicacionAutor
        fields = ["autor_id", "autor_nombre", "tipo_participacion"]


# ======================================================
# 🔹 SERIALIZER PRINCIPAL: ARTÍCULO
# ======================================================
class ArticuloRegistroSerializer(serializers.ModelSerializer):
    autores = PublicacionAutorSerializer(many=True, write_only=True)

    facultad = serializers.PrimaryKeyRelatedField(queryset=Facultad.objects.all())
    carrera = serializers.PrimaryKeyRelatedField(queryset=Carrera.objects.all())
    proyecto = serializers.PrimaryKeyRelatedField(queryset=Proyecto.objects.all())
    pais = serializers.PrimaryKeyRelatedField(queryset=Pais.objects.all())
    ciudad = serializers.PrimaryKeyRelatedField(queryset=Ciudad.objects.all())

    archivo_pdf = serializers.FileField(required=False, allow_null=True)

    class Meta:
        model = Articulo
        fields = [
            "facultad", "carrera", "proyecto",
            "campo_detallado", "campo_especifico",
            "pais", "ciudad", "fuente",
            "fecha_publicacion", "archivo_pdf",
            "nombre_articulo", "base_datos_indexada",
            "codigo_doi", "codigo_issn",
            "nombre_revista", "numero_revista",
            "link_publicacion", "link_revista",
            "factor_impacto", "cuartil", "sjr",
            "autores"
        ]

    def create(self, validated_data):
        autores_data = validated_data.pop("autores", [])
        usuario = self.context["request"].user

        with transaction.atomic():
            tipo, _ = TipoPublicacion.objects.get_or_create(nombre="Artículo de Alto Impacto")
            publicacion = Publicacion.objects.create(
                usuario=usuario,
                tipo=tipo,
                facultad=validated_data.pop("facultad"),
                carrera=validated_data.pop("carrera"),
                proyecto=validated_data.pop("proyecto"),
                campo_detallado=validated_data.pop("campo_detallado"),
                campo_especifico=validated_data.pop("campo_especifico"),
                pais=validated_data.pop("pais"),
                ciudad=validated_data.pop("ciudad"),
                fuente=validated_data.pop("fuente"),
                fecha_publicacion=validated_data.pop("fecha_publicacion"),
                archivo_pdf=validated_data.pop("archivo_pdf", None),
            )

            articulo = Articulo.objects.create(publicacion=publicacion, **validated_data)

            for autor in autores_data:
                PublicacionAutor.objects.create(
                    publicacion=publicacion,
                    autor=autor["autor"],
                    tipo_participacion=autor["tipo_participacion"]
                )

        return articulo
