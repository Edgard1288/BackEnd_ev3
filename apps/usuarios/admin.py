from django.contrib import admin
from .models import Perfil


@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'rut', 'telefono', 'rol_institucional')
    list_filter = ('rol_institucional',)
    search_fields = ('usuario__username', 'rut', 'telefono')
    list_editable = ('rol_institucional',)
    fieldsets = ((None, {'fields': ('usuario', 'rut', 'telefono', 'rol_institucional')}),)
