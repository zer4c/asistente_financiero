# Proyecto Asistente Financiero

Este proyecto por el momento contiene una API REST hecha con el framework FastAPI para promover la educación financiera en jóvenes de Bolivia.

## Características

- Autenticación OAuth2 con tokens Bearer JWT para inicio de sesión y registro.

- Gestión de usuarios con roles diferenciados: ADMIN y USER, donde el administrador tiene permisos completos.

- Módulo de ingresos (incomes) para registrar y categorizar ingresos financieros de los usuarios.

- Utiliza PostgreSQL como gestor de base de datos, manejado a través de ORM (SQLmodel).

- Validación de datos a través de modelos Pydantic para garantizar integridad de la información.

- El proyecto utiliza arquitectura modular con separación de rutas, controladores, servicios y modelos.

- Manejo de errores con HTTPExceptions para errores en tiempo de ejecución.

## Dependencias

- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- [Docker](https://docs.docker.com/get-docker/)

## Instalación

```
git clone git@github.com:zer4c/asistente_financiero.git
cd asistente_financiero
uv sync
```
## Uso del Proyecto

Al ejecutar el comando `uv sync`, la herramienta uv creará un .venv local.

Para activar este entorno virtual utilice:

```
source .venv/bin/activate
```
Para desactivarlo utilice:

```
deactivate
```

Para levantar la base de datos PostgreSQL con Docker Compose:

```
docker-compose up -d
```

Mientras esté activado el entorno virtual puede ejecutar el proyecto, (como entorno de pruebas y desarrollo):

```
fastapi dev src/main.py
```

Esto iniciará el servicio en localhost:8000 y se refrescará con cada cambio, pero esto solo es para desarrollo.

Al terminar todo utilice:

```
docker-compose down
```


## Servicios

### Auth

- localhost:8000/auth
    - obtener token JWT bearer para la autenticacion de un usuario cualquiera. `post /token`

### Users CRUD

Todos los métodos necesitan autenticación con JWT Bearer.

- localhost:8000/users/
    - ROL: USER
        - Actualizar informacion de usuario `patch /me`
        - Actualizar password de usuario `patch /me/password`
        - Eliminar usuario `delete /me`
        - Registrarses `post /signup`
    - ROL: ADMIN
        - crear cualquier tipo de usuario `post /`
        - Obtener una lista de los usuarios en un rango, con 2 query params, skip y limit `get /`
        - Obtener usuario por ID `get /uuid`
        - Actualizar usuario por ID `patch /uuid`
        - Eliminar usuario `delete /uuid`

### Incomes CRUD

Todos los métodos necesitan autenticación con JWT Bearer.

- localhost:8000/incomes/
    - ROL: USER
        - Crear nuevo ingreso `post /`
        - Actualizar ingreso propio `patch /:income_id`
        - Obtener lista de ingresos propios con paginación, con 2 query params: skip y limit `get /`
        - Eliminar ingreso propio `delete /:income_id`
    - ROL: ADMIN
        - Crear categoría de ingreso `post /category`
        - Actualizar categoría de ingreso `put /category`
        - Eliminar categoría de ingreso `delete /category/:category_income_id`
        - Obtener todas las categorías de ingresos `get /category`
`

## Documentación API

La documentación interactiva está disponible en:

- Swagger UI: localhost:8000/docs

