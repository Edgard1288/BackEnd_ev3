from django.urls import path

from . import views

app_name = 'torneos'

urlpatterns = [
    path('', views.lista, name='lista'),
    path('<slug:slug>/cancelar-inscripcion/', views.cancelar_inscripcion, name='cancelar_inscripcion'),
    path('gestion/categorias/', views.categorias, name='categorias'),
    path('gestion/categorias/crear/', views.categoria_crear, name='categoria_crear'),
    path('gestion/categorias/<int:id>/editar/', views.categoria_editar, name='categoria_editar'),
    path('gestion/categorias/<int:id>/eliminar/', views.categoria_eliminar, name='categoria_eliminar'),
    path('gestion/', views.gestion, name='gestion'),
    path('gestion/crear/', views.crear, name='crear'),
    path('gestion/<int:id>/editar/', views.editar, name='editar'),
    path('gestion/<int:id>/eliminar/', views.eliminar, name='eliminar'),
    path('<slug:slug>/', views.detalle, name='detalle'),
]
