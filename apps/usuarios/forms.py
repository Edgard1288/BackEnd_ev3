from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


from .models import Perfil
from django.db import transaction


class RegistroForm(UserCreationForm):
    rut = forms.CharField(max_length=12, label='RUT')
    telefono = forms.CharField(max_length=20, label='Teléfono')
    rol_institucional = forms.ChoiceField(choices=Perfil.ROLES, label='Rol institucional')

    @transaction.atomic
    def save(self, commit=True):
        usuario = super().save(commit=commit)
        if commit:
            Perfil.objects.update_or_create(usuario=usuario, defaults={
                'rut': self.cleaned_data['rut'],
                'telefono': self.cleaned_data['telefono'],
                'rol_institucional': self.cleaned_data['rol_institucional'],
            })
        return usuario


    first_name = forms.CharField(max_length=50, required=True, label="Nombres", widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(max_length=50, required=True, label="Apellidos", widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(required=True, label="Correo Electrónico", widget=forms.EmailInput(attrs={'class': 'form-control'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
        self.password1_empty = self.is_bound and not self.data.get('password1')
        self.password2_empty = self.is_bound and not self.data.get('password2')
        if self.is_bound:
            errors = self.errors
            for name, field in self.fields.items():
                if name not in errors and not (field.required and not self.data.get(name)):
                    continue
                field.widget.attrs['class'] += ' is-invalid'
                if field.required and not self.data.get(name):
                    error_message = "Este campo está vacío."
                else:
                    error_message = str(errors[name][0])
                field.widget.attrs['data-error-message'] = error_message

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))