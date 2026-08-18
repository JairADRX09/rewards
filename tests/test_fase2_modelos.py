import pytest
from sqlalchemy.exc import IntegrityError

from extensions import db
from models.categoria import Categoria
from models.historial import Historial
from models.logro import Logro


def test_categoria_tiene_nombre_unico(session):
    session.add(Categoria(nombre="Programacion"))
    session.add(Categoria(nombre="Programacion"))

    with pytest.raises(IntegrityError):
        session.commit()


def test_logro_pertenece_a_categoria(session):
    categoria = Categoria(nombre="Estudio")
    logro = Logro(nombre="Leer docs", categoria=categoria)
    session.add(logro)
    session.commit()

    assert logro.categoria.nombre == "Estudio"
    assert categoria.logros == [logro]


def test_historial_guarda_snapshot_del_progreso(session):
    categoria = Categoria(nombre="Salud")
    logro = Logro(nombre="Caminar", categoria=categoria)
    movimiento = Historial(
        logro=logro,
        puntos_agregados=1,
        puntos_antes=0,
        puntos_despues=1,
        nivel_anterior=1,
        nivel_nuevo=1,
        subio_de_nivel=False,
    )
    session.add(movimiento)
    session.commit()

    assert movimiento.logro == logro
    assert movimiento.fecha is not None
    assert movimiento.hora is not None
