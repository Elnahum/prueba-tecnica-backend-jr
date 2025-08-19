# API REST para Gestión de Tareas

Esta es una API REST desarrollada con Django y Django REST Framework para la gestión de tareas (Todo List).

## Características

- Operaciones CRUD completas para tareas
- Autenticación básica (Basic Auth)
- Base de datos SQLite
- Manejo de errores adecuado

## Instalación y configuración

1. Clonar el repositorio
2. Crear un entorno virtual: `python -m venv venv`
3. Activar el entorno virtual:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`
4. Instalar dependencias: `pip install -r requirements.txt`
5. Aplicar migraciones: `python manage.py migrate`
6. Ejecutar el servidor: `python manage.py runserver`

## Uso de la API

### Autenticación

La API utiliza autenticación básica. Las credenciales por defecto son:
- Usuario: `user`
- Contraseña: `password`

### Endpoints

- `GET /tasks` - Obtener todas las tareas
- `POST /tasks` - Crear una nueva tarea
- `GET /tasks/{id}` - Obtener una tarea específica
- `PUT /tasks/{id}` - Actualizar una tarea
- `DELETE /tasks/{id}` - Eliminar una tarea

### Ejemplos de uso con curl

#### Crear una tarea
```bash
curl -X POST -H "Authorization: Basic dXNlcjpwYXNzd29yZA==" -H "Content-Type: application/json" -d '{"title": "Mi tarea", "description": "Descripción de la tarea", "completed": false}' http://localhost:8000/tasks

#### Obtener todas las tareas 

curl -H "Authorization: Basic dXNlcjpwYXNzd29yZA==" http://localhost:8000/tasks

####Actualizar una tarea

curl -X PUT -H "Authorization: Basic dXNlcjpwYXNzd29yZA==" -H "Content-Type: application/json" -d '{"title": "Tarea actualizada", "completed": true}' http://localhost:8000/tasks/1

####Eliminar una tarea

curl -X DELETE -H "Authorization: Basic dXNlcjpwYXNzd29yZA==" http://localhost:8000/tasks/1

# Crear tarea
curl -X POST -H "Authorization: Basic dXNlcjpwYXNzd29yZA==" -H "Content-Type: application/json" -d '{"title": "Mi tarea", "description": "Descripción", "completed": false}' http://localhost:8000/tasks

# Obtener tareas
curl -H "Authorization: Basic dXNlcjpwYXNzd29yZA==" http://localhost:8000/tasks