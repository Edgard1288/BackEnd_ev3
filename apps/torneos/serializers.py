
from rest_framework import serializers
from django.utils.text import slugify

from .models import CategoriaJuego, TorneoEvento


class IdentificadorSerializer(serializers.ModelSerializer):

    def validate(self, attrs):

        instancia = self.instance

        nombre = attrs.get(
            'nombre',
            getattr(instancia, 'nombre', '')
        )

        slug = attrs.get(
            'slug',
            getattr(instancia, 'slug', '')
        )

        if not slug:
            slug = slugify(nombre)

        if not slug:
            raise serializers.ValidationError({
                'slug': 'El identificador no puede estar vacío.'
            })

        consultas = self.Meta.model.objects.filter(slug=slug)

        if instancia:
            consultas = consultas.exclude(pk=instancia.pk)

        if consultas.exists():
            raise serializers.ValidationError({
                'slug': 'Este identificador ya existe.'
            })

        attrs['slug'] = slug

        return attrs


class CategoriaJuegoSerializer(IdentificadorSerializer):

    class Meta:
        model = CategoriaJuego
        fields = '__all__'


class TorneoEventoSerializer(IdentificadorSerializer):

    categoria_nombre = serializers.ReadOnlyField(
        source='categoria.nombre'
    )

    cupos_disponibles = serializers.ReadOnlyField()

    precio_formateado = serializers.ReadOnlyField()

    def validate_costo_inscripcion(self, valor):

        if valor < 0:
            raise serializers.ValidationError(
                'El costo no puede ser negativo.'
            )

        return valor

    def validate_cupos_maximos(self, valor):

        if valor < 0:
            raise serializers.ValidationError(
                'Los cupos no pueden ser negativos.'
            )

        return valor

    class Meta:
        model = TorneoEvento
        fields = '__all__'
