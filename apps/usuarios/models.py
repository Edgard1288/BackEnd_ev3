from django.conf import settings
from django.db import models


class Perfil(models.Model):
    ROLES = [('estudiante', 'Estudiante'), ('docente', 'Docente'), ('funcionario', 'Funcionario'), ('externo', 'Externo')]
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='perfil')
    rut = models.CharField(max_length=12, blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    rol_institucional = models.CharField(max_length=20, choices=ROLES, default='externo')

    def __str__(self):
        return str(self.usuario)
