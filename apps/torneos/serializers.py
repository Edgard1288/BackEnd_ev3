from rest_framework import serializers
from .models import CategoriaJuego, TorneoEvento


class CategoriaJuegoSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaJuego
        fields = '__all__'


class TorneoEventoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')
    cupos_disponibles = serializers.ReadOnlyField()
    precio_formateado = serializers.ReadOnlyField()

    class Meta:
        model = TorneoEvento
        fields = '__all__'