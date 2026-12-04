from django import forms
from django.utils.text import slugify
from .models import TorneoEvento, CategoriaJuego


class IdentificadorForm(forms.ModelForm):
    def clean_slug(self):
        slug = self.cleaned_data.get('slug') or slugify(self.cleaned_data.get('nombre', ''))
        if not slug:
            raise forms.ValidationError('Ingresa un identificador válido.')
        if self._meta.model.objects.filter(slug=slug).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError('Este identificador ya existe.')
        return slug


class TorneoEventoForm(IdentificadorForm):
    class Meta:
        model = TorneoEvento
        fields = ('nombre', 'slug', 'categoria', 'organizador', 'reglas',
                  'costo_inscripcion', 'cupos_maximos', 'banner', 'estado', 'activo')

    def clean_costo_inscripcion(self):
        valor = self.cleaned_data['costo_inscripcion']
        if valor < 0:
            raise forms.ValidationError('El costo no puede ser negativo.')
        return valor

    def clean_cupos_maximos(self):
        valor = self.cleaned_data['cupos_maximos']
        if valor < 0:
            raise forms.ValidationError('Los cupos no pueden ser negativos.')
        return valor


class CategoriaJuegoForm(IdentificadorForm):
    class Meta:
        model = CategoriaJuego
        fields = ('nombre', 'slug', 'descripcion', 'activo')
