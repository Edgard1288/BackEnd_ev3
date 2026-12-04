from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group, Permission
from django.db import transaction

from apps.torneos.models import CategoriaJuego, TorneoEvento


User = get_user_model()


class Command(BaseCommand):

    help = 'Carga datos de demostración y restablece las dos cuentas de la defensa.'
    requires_migrations_checks = True

    @transaction.atomic
    def handle(self, *args, **kwargs):

        # =========================
        # SUPERUSUARIO
        # =========================

        admin, _ = User.objects.get_or_create(
            username='admin'
        )

        admin.email = 'admin@ggarena.cl'
        admin.is_staff = True
        admin.is_superuser = True
        admin.is_active = True

        if not admin.check_password('admin'):
            admin.set_password('admin')
        admin.save()

        self.stdout.write(
            self.style.SUCCESS('Superusuario admin configurado.')
        )

        # =========================
        # GRUPO DE OPERADORES
        # =========================

        grupo, _ = Group.objects.get_or_create(
            name='Operador_Torneos'
        )

        permisos = Permission.objects.filter(
            content_type__app_label='torneos',
            codename__in=[
                'view_torneoevento',
                'add_torneoevento',
                'change_torneoevento',
                'view_categoriajuego',
            ]
        )

        grupo.permissions.set(permisos)

        self.stdout.write(
            self.style.SUCCESS('Grupo Operador_Torneos configurado.')
        )

        # =========================
        # USUARIO OPERADOR
        # =========================

        operador, _ = User.objects.get_or_create(
            username='operador1'
        )

        operador.first_name = 'Operador'
        operador.last_name = 'Torneos'
        operador.email = 'operador@ggarena.cl'

        operador.is_staff = True
        operador.is_superuser = False
        operador.is_active = True

        if not operador.check_password('operador123'):
            operador.set_password('operador123')
        operador.save()

        operador.user_permissions.clear()
        operador.groups.set([grupo])

        self.stdout.write(
            self.style.SUCCESS('Usuario operador1 configurado.')
        )

        # =========================
        # CATEGORÍAS
        # =========================

        categorias_data = [

            (
                'FPS Tactical',
                'Juegos de disparos tácticos por equipos.'
            ),

            (
                'Fighting Games',
                'Juegos de pelea uno contra uno.'
            ),

            (
                'MOBA',
                'Juegos de estrategia y batalla multijugador.'
            ),

            (
                'Battle Royale',
                'Juegos de supervivencia por escuadras.'
            ),

        ]

        categorias = {}

        for nombre, descripcion in categorias_data:

            categoria, _ = CategoriaJuego.objects.get_or_create(
                nombre=nombre,
                defaults={
                    'descripcion': descripcion,
                    'activo': True
                }
            )

            categorias[nombre] = categoria

        # =========================
        # TORNEOS
        # =========================

        torneos_data = [

            (
                'Copa Smash Ultimate Chillán',
                'Fighting Games',
                'GG-Arena South',
                'Formato de doble eliminación.',
                12000,
                32,
                'abierto'
            ),

            (
                'Valorant 5v5 Open Series',
                'FPS Tactical',
                'Riot Community',
                'Mejor de tres mapas. Anticheat obligatorio.',
                25000,
                16,
                'abierto'
            ),

            (
                'League of Legends 5v5 Cup',
                'MOBA',
                'GG-Arena Central',
                'Fase de grupos y playoffs.',
                30000,
                8,
                'abierto'
            ),

            (
                'Street Fighter 6 Regional Chile',
                'Fighting Games',
                'Capcom Pro Tour Chile',
                'FT2 en grupos y FT3 en Top 8.',
                15000,
                64,
                'en_curso'
            ),

        ]

        for nombre, categoria, organizador, reglas, costo, cupos, estado in torneos_data:

            if TorneoEvento.objects.filter(nombre=nombre).exists():
                continue
            TorneoEvento.objects.create(
                nombre=nombre,
                categoria=categorias[categoria],
                organizador=organizador,
                reglas=reglas,
                costo_inscripcion=costo,
                cupos_maximos=cupos,
                estado=estado,
                activo=True,
            )

        self.stdout.write(
            self.style.SUCCESS(
                'Datos de prueba cargados correctamente.'
            )
        )

        self.stdout.write('---------------------------')
        self.stdout.write('Administrador: admin / admin')
        self.stdout.write('Operador: operador1 / operador123')
        self.stdout.write('---------------------------')
