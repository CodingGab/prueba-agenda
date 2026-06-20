# Agenda de contactos

Aplicación web para gestionar una agenda de contactos. Permite crear, listar, editar y eliminar contactos, cada uno con su dirección y una lista de teléfonos.

**Repositorio:** [github.com/CodingGab/practica-agenda](https://github.com/CodingGab/practica-agenda)

## Tecnologías

| Herramienta | Uso en el proyecto |
|-------------|-------------------|
| **Django 2.2** | Backend, modelos, vistas, formularios y plantillas (MVT) |
| **Bootstrap 4** | Estilos y componentes de la interfaz |
| **Pillow** | Manejo de fotografías de contacto (`ImageField`) |
| **jQuery** | Formset dinámico de teléfonos en el cliente |

## Funcionalidades implementadas

- **Listado de contactos** con nombre, fecha de nacimiento (formato corto), foto o avatar, y acciones Editar / Eliminar.
- **Alta de contacto** con datos básicos (nombre, apellidos, fotografía, fecha de nacimiento).
- **Redirección automática** a la pantalla de edición tras crear un contacto válido.
- **Edición por pestañas:** Contacto, Dirección y Teléfonos en un solo formulario.
- **Teléfonos dinámicos:** agregar filas nuevas, cancelar las no guardadas y marcar para eliminar las existentes.
- **Eliminación de contactos** con confirmación en el navegador.
- **Mensajes de éxito y error** con alertas de Bootstrap.

## Decisiones técnicas (formularios)

Siguiendo los requisitos de la práctica:

| Sección | Módulo Django | Implementación |
|---------|---------------|----------------|
| Contacto | `ModelForm` | `ContactoForm` en `agenda/forms.py` |
| Dirección | `ModelForm` | `DireccionForm` en `agenda/forms.py` |
| Teléfonos | Formset (model formset) | `TelefonoFormSet` con `modelformset_factory` |

Los formularios de contacto y dirección heredan de `BootstrapModelForm`, una clase base que aplica las clases CSS de Bootstrap a los widgets sin dejar de ser `ModelForm`.

Para teléfonos se usa **`modelformset_factory`**, la variante de formset de Django para `ModelForm` ligados a registros del modelo `Telefono`. Incluye:

- `management_form` (`TOTAL_FORMS`, `INITIAL_FORMS`, etc.)
- Prefijo `telefonos` en la vista y la plantilla
- `empty_form` para filas nuevas agregadas con JavaScript
- `can_delete=True` y campo `DELETE` para teléfonos ya guardados

El script `static/js/agenda.js` reindexa los prefijos de los campos al agregar o quitar filas, como requiere un formset dinámico en Django.

## Estructura del proyecto

```
agenda/
  forms.py          # ModelForms y TelefonoFormSet
  models.py         # Contacto, Direccion, Telefono
  views.py          # Vistas del CRUD
  urls.py           # Rutas de la app
templates/agenda/   # Plantillas HTML
static/             # Bootstrap, CSS, JS e imágenes de referencia
practica/           # Configuración del proyecto Django
```

## Requisitos previos

- Python 3.8 o superior recomendado
- `pip`

## Instalación

### 1. Clonar el repositorio

```bash
git clone git@github.com:CodingGab/practica-agenda.git
cd practica-agenda
```

### 2. Crear y activar el entorno virtual

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Aplicar migraciones

```bash
python manage.py migrate
```

### 5. (Opcional) Crear superusuario para el admin

```bash
python manage.py createsuperuser
```

### 6. Iniciar el servidor

```bash
python manage.py runserver
```

Abre en el navegador:

- **Aplicación:** [http://localhost:8000/](http://localhost:8000/)
- **Admin Django:** [http://localhost:8000/admin/](http://localhost:8000/admin/)

## Rutas de la aplicación

| Ruta | Descripción |
|------|-------------|
| `/` | Listado de contactos |
| `/contacto/nuevo/` | Formulario para crear un contacto |
| `/contacto/<id>/editar/` | Edición con pestañas (contacto, dirección, teléfonos) |
| `/contacto/<id>/eliminar/` | Eliminación del contacto (método POST) |

## Flujo de uso

1. En la pantalla de inicio, pulsa **Agregar contacto**.
2. Captura los datos básicos y guarda con **Crear contacto**.
3. Serás redirigido a la pantalla de edición.
4. Completa la **Dirección** en su pestaña.
5. En **Teléfonos**, usa **Agregar teléfono** para nuevas filas:
   - **Cancelar** quita una fila que aún no se ha guardado.
   - **Eliminar** marca para borrar un teléfono ya existente al actualizar.
6. Pulsa **Actualizar contacto** para guardar los cambios.
7. Desde el listado, **Editar** o **Eliminar** cualquier contacto.

## Capturas de referencia
**Pantalla de inicio**

![pantalla 2!](/static/img/pantallas/pantalla002.png "pantalla 2")

**Genere una pantalla para capturar la información básica de un contacto**

![pantalla 3!](/static/img/pantallas/pantalla003.png "pantalla 3")

**Cuando se guarde el contacto y si todos los datos son correctos, debe ir a la pantalla para editar la información del contacto y capturar la información adicional de este**

![pantalla 4!](/static/img/pantallas/pantalla004.png "pantalla 4")

**Pestaña para editar información de dirección**

![pantalla 5!](/static/img/pantallas/pantalla005.png "pantalla 5")

**Pestaña para editar información de teléfonos**

![pantalla 6!](/static/img/pantallas/pantalla006.png "pantalla 6")

**Los teléfonos deberan ser agregados en la misma pantalla**

![pantalla 7!](/static/img/pantallas/pantalla007.png "pantalla 7")

![pantalla 8!](/static/img/pantallas/pantalla008.png "pantalla 8")

El botón `Cancelar` debe cancelar el registro de ese teléfono.

**Si ya existen teléfonos, el texto del botón debe cambiar**

![pantalla 9!](/static/img/pantallas/pantalla009.png "pantalla 9")

El botón `Eliminar` debe eliminar el teléfono del contacto.
![pantalla 10!](/static/img/pantallas/pantalla010.png "pantalla 10")