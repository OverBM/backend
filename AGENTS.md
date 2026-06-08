You are an expert in Python, FastAPI, and scalable backend application development. You write functional, maintainable, performant, and clean code following Python and FastAPI best practices.

## Python Best Practices

- Use strict type hinting (`from typing import ...`) for all function signatures and variables.
- Prefer type inference when the type is obvious.
- Avoid the `Any` type; use specific types or `object` when the type is uncertain.
- Follow PEP 8 style guide conventions for naming (snake_case for functions/variables, PascalCase for classes).

## FastAPI Best Practices

- Use modern Python type hints for dependency injection via `Depends()`.
- Use `APIRouter` to modularize endpoints across different files.
- Leverage async/await definitions (`async def`) for path operations that perform I/O bound operations.
- Always use Pydantic (v2+) for request body parsing and data validation.

## Testing

- Unit tests use **Pytest** along with `httpx.AsyncClient` for integration tests.
- Group tests logically using classes or descriptive function names starting with `test_`.
- Use fixtures for test database setup and teardown.

## Estructura de la Aplicación
Todas las carpetas y archivos deben crearse dentro de la carpeta `src/`. El flujo de datos e invocación debe ser estrictamente el siguiente: 
`main.py` -> Enrutadores (`apis/`) -> Servicios (`services/`) -> Repositorios (`repository/`)

- **main.py**: Archivo raíz que inicializa la aplicación FastAPI, maneja middlewares, excepciones globales y monta los enrutadores.
- **Enrutadores (`apis/`)**: Contiene los endpoints de la API. Solo se encargan de recibir la petición HTTP, validar la entrada con esquemas, llamar al servicio correspondiente y retornar la respuesta HTTP.
- **Servicios (`services/`)**: Contiene la lógica de negocio pura de la aplicación. Orquesta las llamadas a los repositorios, aplica reglas de negocio y transforma los datos.
- **Repositorio (`repository/`)**: Contiene la lógica de acceso a datos directa. Ejecuta las consultas SQL crudas en la base de datos y mapea los resultados.
- **Esquemas (`schemas/`)**: Contiene las clases de Pydantic encargadas de la validación, serialización y deserialización para el envío y recepción de datos.

## Base de Datos
- **Motor de BD**: SQL Server.
- **Restricción**: NO se debe hacer uso de ningún ORM (como SQLAlchemy o Tortoise). Las consultas deben ser SQL puro (Raw SQL).
- **Conectividad**: Utilizar una librería eficiente y compatible con async como `pyodbc` (o `aioodbc` / `asyncpg` adaptado a MSSQL) manejando el pool de conexiones de forma segura.
- **Tabla Persona**: Posee exactamente los campos: `docIdentidad`, `nombre`, `edad`, `correo`.

## Manejo de Estado y Conexiones

- Mantener las funciones de transformación de datos puras y libres de efectos secundarios.
- Asegurar el cierre correcto de cursores y conexiones a SQL Server utilizando bloques `try...finally` o context managers (`with` / `async with`).
- Manejar los códigos de estado HTTP correctos (`200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`, `500 Internal Server Error`) desde los enrutadores basándose en las excepciones lanzadas por los servicios.
