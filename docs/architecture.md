# Arquitectura

## Capas

`models/` define entidades SQLAlchemy.

`services/` concentra validaciones, reglas de negocio, calculos y persistencia.

`cli/` contiene entrada/salida de terminal. Esta capa no debe importar `db` ni escribir consultas.

`migrations/` contiene la evolucion controlada de la base de datos mediante Flask-Migrate.

## Decision sobre Flask-SQLAlchemy

La semilla menciona Flask, SQLAlchemy, Flask-Migrate y SQLite. El proyecto usa
`Flask-SQLAlchemy` como integracion liviana entre Flask y SQLAlchemy porque es el
camino habitual para trabajar con Flask-Migrate. La base ORM sigue siendo
SQLAlchemy y la base de datos sigue siendo SQLite.

## Reglas verificables

- No mezclar `input()` o `print()` en servicios.
- No usar SQL manual en servicios.
- No borrar fisicamente logros ni historial.
- Evolucionar tablas mediante migraciones.
