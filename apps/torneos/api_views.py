from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render
from .models import TorneoEvento, CategoriaJuego
from .serializers import TorneoEventoSerializer, CategoriaJuegoSerializer


def vista_api_torneos(request):
    categorias = CategoriaJuego.objects.filter(activo=True)
    return render(request, 'torneos/api_torneos.html', {'categorias': categorias})

@api_view(['GET', 'POST'])
def torneo_list(request):
    if request.method == 'GET':
        torneos = TorneoEvento.objects.filter(activo=True)
        serializer = TorneoEventoSerializer(torneos, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = TorneoEventoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def torneo_detail(request, pk):
    try:
        torneo = TorneoEvento.objects.get(pk=pk)
    except TorneoEvento.DoesNotExist:
        return Response({'error': 'Torneo no encontrado'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TorneoEventoSerializer(torneo)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        serializer = TorneoEventoSerializer(torneo, data=request.data, partial=(request.method == 'PATCH'))
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        torneo.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def categoria_list(request):
    categorias = CategoriaJuego.objects.filter(activo=True)
    serializer = CategoriaJuegoSerializer(categorias, many=True)
    return Response(serializer.data)