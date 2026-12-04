
from django.urls import path

from . import api_views

urlpatterns = [

    path(
        'torneos/',
        api_views.torneo_list,
        name='api_torneo_list'
    ),

    path(
        'torneos/<int:pk>/',
        api_views.torneo_detail,
        name='api_torneo_detail'
    ),

    path(
        'categorias/',
        api_views.categoria_list,
        name='api_categoria_list'
    ),

    path(
        'categorias/<int:pk>/',
        api_views.categoria_detail,
        name='api_categoria_detail'
    ),

    path(
        'consumo-front/',
        api_views.vista_api_torneos,
        name='vista_api_torneos'
    ),

]
