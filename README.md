# Sistema Profesional de Logros

Aplicacion de terminal para gestionar logros personales con persistencia en SQLite.

## Stack

- Flask como contenedor de configuracion y contexto de aplicacion.
- SQLAlchemy mediante Flask-SQLAlchemy para la integracion con Flask.
- Flask-Migrate/Alembic para migraciones.
- SQLite como base de datos local.

## Fases implementadas

- Fase 1: app factory, configuracion, extensiones y estructura modular.
- Fase 2: modelos `Categoria`, `Logro` e `Historial`.
- Fase 3: reglas de negocio en servicios.
- Fase 4: experiencia CLI, busquedas, estadisticas y notificaciones.
- Fase 5: migraciones, contratos de arquitectura y preparacion para crecer.

## Comandos

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\flask.exe --app app db upgrade
.\.venv\Scripts\python.exe main.py
```

## Flujo basico en terminal

1. Entra a `Categorias` y crea una categoria, por ejemplo `Estudio`.
2. Entra a `Logros` y crea un logro. Cuando pida categoria puedes escribir `Estudio` o el ID.
3. Entra a `Logros > Agregar puntos`. El sistema lista los logros activos y puedes elegir por nombre o ID.

## Regla de arquitectura

Los modulos en `cli/` solo piden datos, muestran mensajes y llaman servicios.
Los modulos en `services/` contienen reglas de negocio y operaciones de base de datos.
Los modelos en `models/` representan entidades persistentes.
