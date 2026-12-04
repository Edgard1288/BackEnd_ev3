
## Ficha de Registro de la Propuesta

* **Nombre de la Organización:** GG-Arena Esports & Tournaments
* **Modelo de Negocio / Giro:** Plataforma de organización de torneos de deportes electrónicos, arriendo/reserva de pases y gestión de aforos.
* **Integrantes del Equipo:**
  * Edgard García — Ingeniería en Informática (INACAP Sede Chillán)
  * Jose García — Ingeniería en Informática (INACAP Sede Chillán)
* **Entidad de Contexto / Agrupación (ORM):** CategoriaJuego (ej: Fighting Games, FPS Tactical, MOBA, Battle Royale / Speedrun)
* **Entidad Principal Gestionable (ORM):** TorneoEvento (con tarifa de inscripción, aforo/cupos máximos, fecha del evento, banner promocional y estado operativo)
* **Propósito de la Sesión (request.session):** Planificador de pases y cotización de inscripciones a torneos con asignación de cupos por equipo, recargo por servicio (10%), IVA (19%) y comprobante de reserva.

---

## Arquitectura modular (MTV)

```text
BackEnd_ev3/
  .env.example
  .gitignore
  requirements.txt
  manage.py
  config/             # settings y URLs
  apps/
    core/
    usuarios/         # autenticación y perfiles
    torneos/          # categorías, torneos y CRUD
    pedidos/          # carrito y comprobantes
    catalogo/         # módulo heredado
  templates/
    core/
    usuarios/
    torneos/
    pedidos/
    pases/
```

## Instalación local (Windows PowerShell)

1. Abre una terminal en la raíz del proyecto.
2. Crea el entorno virtual: `python -m venv .venv`.
3. Instala dependencias: `.\.venv\Scripts\python.exe -m pip install -r requirements.txt`.
4. Copia la configuración: `Copy-Item .env.example .env`. Cambia la clave secreta para cualquier entorno no local.
5. Aplica migraciones: `.\.venv\Scripts\python.exe manage.py migrate`.
6. Carga datos de demostración: `.\.venv\Scripts\python.exe manage.py poblar_datos`.
7. Inicia Django: `.\.venv\Scripts\python.exe manage.py runserver`.
8. Abre http://127.0.0.1:8000/ y entra a la gestión con la cuenta de prueba.

## Credenciales de prueba

En una base nueva, el comando de población crea el administrador local:
- Usuario: `admin`
- Contraseña: `admin`

Solo para desarrollo local. Si ya existe el usuario, el comando no modifica su contraseña.
Un jugador puede registrarse desde la interfaz, ingresando RUT, teléfono y rol institucional.
La gestión de categorías está en /torneos/gestion/categorias/ y el Admin en /admin/.

## Bitácora de prompts de Inteligencia Artificial

Casos de la sesión de corrección (03/12/2026); los prompts se resumen a partir de las observaciones entregadas a la IA.

| Caso | Prompt resumido | Resultado y revisión |
| --- | --- | --- |
| 1 | Incorporar .env.example y corregir las exclusiones de Git. | Plantilla de entorno, configuración y reglas para caché, SQLite y media. |
| 2 | Implementar ModelAdmin, validaciones clean y CRUD de CategoriaJuego fuera del Admin. | Formularios, rutas protegidas, plantillas, baja lógica y administración personalizada. |
| 3 | Crear Perfil con RUT, teléfono y rol institucional y completar README. | Modelo, migración, formulario de registro, visualización de perfil y documentación de instalación. |

## Verificación

Ejecuta `python manage.py check` y `python manage.py test` desde el entorno instalado.
