from django.test import TestCase
from django.contrib.auth.models import User
from .forms import CategoriaJuegoForm, TorneoEventoForm
from .models import CategoriaJuego, TorneoEvento


class CorreccionesTests(TestCase):
    def test_crud_categoria(self):
        self.client.force_login(User.objects.create_user(username='staff', is_staff=True))
        url = '/torneos/gestion/categorias/'
        self.assertEqual(self.client.post(url+'crear/', {'nombre':'Prueba','slug':'prueba','descripcion':'Test','activo':'on'}).status_code,302)
        c = CategoriaJuego.objects.get(slug='prueba')
        self.assertEqual(self.client.post(url+f'{c.pk}/editar/', {'nombre':'Editada','slug':'prueba','descripcion':'Test','activo':'on'}).status_code,302)
        self.assertEqual(self.client.post(url+f'{c.pk}/eliminar/').status_code,302)
        c.refresh_from_db()
        self.assertEqual(c.nombre,'Editada')
        self.assertFalse(c.activo)

    def test_slug_duplicado_y_cantidades(self):
        c = CategoriaJuego.objects.create(nombre='Prueba', descripcion='Test')
        TorneoEvento.objects.create(nombre='Copa', categoria=c, organizador='Test', reglas='Test', costo_inscripcion=0, cupos_maximos=5)
        form = TorneoEventoForm({'nombre':'Otra','slug':'copa','categoria':c.pk,'organizador':'Test','reglas':'Test','costo_inscripcion':-1,'cupos_maximos':-1,'estado':'abierto','activo':'on'})
        self.assertFalse(form.is_valid())
        self.assertTrue({'slug','costo_inscripcion','cupos_maximos'}.issubset(form.errors))
