
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import BasePermission, IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from django.shortcuts import render
from django.db.models.deletion import ProtectedError

from .models import TorneoEvento, CategoriaJuego
from .serializers import (
    TorneoEventoSerializer,
    CategoriaJuegoSerializer
)


class PermisoModelo(BasePermission):
    acciones = {
        'GET': 'view',
        'HEAD': 'view',
        'POST': 'add',
        'PUT': 'change',
        'PATCH': 'change',
        'DELETE': 'delete',
    }

    def has_permission(self, request, view):
        if request.method == 'OPTIONS':
            return True
        accion = self.acciones.get(request.method)
        if accion is None:
            return False
        modelo = self.modelo._meta
        return request.user.has_perm(f'{modelo.app_label}.{accion}_{modelo.model_name}')


class PermisoTorneo(PermisoModelo):
    modelo = TorneoEvento


class PermisoCategoria(PermisoModelo):
    modelo = CategoriaJuego


def vista_api_torneos(request):
    return render(request, 'torneos/api_torneos.html')


# =========================
# API DE TORNEOS
# =========================
# En la defensa, descomentar el decorador de cada una de las cuatro vistas CRUD.

@api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated, PermisoTorneo])
def torneo_list(request):

    if request.method == 'GET':

        torneos = TorneoEvento.objects.all()

        serializer = TorneoEventoSerializer(
            torneos,
            many=True
        )

        return Response(serializer.data)

    if request.method == 'POST':

        serializer = TorneoEventoSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# @permission_classes([IsAuthenticated, PermisoTorneo])
def torneo_detail(request, pk):

    try:
        torneo = TorneoEvento.objects.get(pk=pk)

    except TorneoEvento.DoesNotExist:

        return Response(
            {'error': 'Torneo no encontrado'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':

        serializer = TorneoEventoSerializer(torneo)

        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:

        serializer = TorneoEventoSerializer(
            torneo,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == 'DELETE':

        torneo.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


# =========================
# API DE CATEGORÍAS
# =========================

@api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated, PermisoCategoria])
def categoria_list(request):

    if request.method == 'GET':

        categorias = CategoriaJuego.objects.all()

        serializer = CategoriaJuegoSerializer(
            categorias,
            many=True
        )

        return Response(serializer.data)

    if request.method == 'POST':

        serializer = CategoriaJuegoSerializer(
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# @permission_classes([IsAuthenticated, PermisoCategoria])
def categoria_detail(request, pk):

    try:
        categoria = CategoriaJuego.objects.get(pk=pk)

    except CategoriaJuego.DoesNotExist:

        return Response(
            {'error': 'Categoría no encontrada'},
            status=status.HTTP_404_NOT_FOUND
        )

    if request.method == 'GET':

        serializer = CategoriaJuegoSerializer(categoria)

        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:

        serializer = CategoriaJuegoSerializer(
            categoria,
            data=request.data,
            partial=(request.method == 'PATCH')
        )

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    if request.method == 'DELETE':

        try:
            categoria.delete()

        except ProtectedError:

            return Response(
                {
                    'error': 'No se puede eliminar una categoría con torneos asociados.'
                },
                status=status.HTTP_409_CONFLICT
            )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )
