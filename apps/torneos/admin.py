from django.contrib import admin
from .models import CategoriaJuego, Inscripcion, TorneoEvento
from .forms import CategoriaJuegoForm, TorneoEventoForm


@admin.register(CategoriaJuego)
class CategoriaJuegoAdmin(admin.ModelAdmin):
    form = CategoriaJuegoForm
    list_display = ('nombre', 'slug', 'activo')
    list_filter = ('activo',)
    search_fields = ('nombre', 'slug')
    list_editable = ('activo',)
    fieldsets = ((None, {'fields': ('nombre', 'slug', 'descripcion', 'activo')}),)


@admin.register(TorneoEvento)
class TorneoEventoAdmin(admin.ModelAdmin):
    form = TorneoEventoForm
    list_display = ('nombre', 'categoria', 'costo_inscripcion', 'cupos_maximos', 'estado', 'activo')
    list_filter = ('categoria', 'estado', 'activo')
    search_fields = ('nombre', 'slug', 'organizador')
    list_editable = ('estado', 'activo')
    fieldsets = (
        ('Identificación', {'fields': ('nombre', 'slug', 'categoria', 'organizador')}),
        ('Detalles', {'fields': ('reglas', 'banner', 'costo_inscripcion', 'cupos_maximos')}),
        ('Estado', {'fields': ('estado', 'activo')}),
    )


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ('torneo', 'usuario', 'fecha_inscripcion')
    list_filter = ('fecha_inscripcion', 'torneo')
    search_fields = ('usuario__username', 'torneo__nombre')
    readonly_fields = ('fecha_inscripcion',)
    fieldsets = ((None, {'fields': ('torneo', 'usuario', 'fecha_inscripcion')}),)
