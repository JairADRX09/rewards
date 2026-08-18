import pytest

from models.categoria import Categoria
from models.logro import Logro
from services.categorias_service import archivar_categoria, crear_categoria
from services.exceptions import BusinessRuleError, ValidationError
from services.logros_service import agregar_puntos, archivar_logro, crear_logro, listar_logros
from services.niveles_service import calcular_nivel


def test_calcular_nivel_por_puntos_acumulados():
    assert calcular_nivel(0, puntos_por_nivel=10, nivel_maximo=5) == 1
    assert calcular_nivel(9, puntos_por_nivel=10, nivel_maximo=5) == 1
    assert calcular_nivel(10, puntos_por_nivel=10, nivel_maximo=5) == 2
    assert calcular_nivel(99, puntos_por_nivel=10, nivel_maximo=5) == 5


def test_crear_categoria_valida_nombre_y_duplicados(session):
    categoria = crear_categoria(" Programacion ")

    assert categoria.nombre == "Programacion"
    with pytest.raises(ValidationError):
        crear_categoria("programacion")


def test_crear_logro_valida_categoria_y_parametros(session):
    categoria = crear_categoria("Lectura")
    logro = crear_logro("Leer SQLAlchemy", categoria.id, puntos_por_nivel=5, nivel_maximo=3)

    assert logro.nivel_actual == 1
    with pytest.raises(ValidationError):
        crear_logro("", categoria.id)
    with pytest.raises(ValidationError):
        crear_logro("Invalido", categoria.id, puntos_por_nivel=0)


def test_agregar_puntos_actualiza_logro_y_crea_historial(session):
    categoria = crear_categoria("Estudio")
    logro = crear_logro("Practicar Flask", categoria.id, puntos_por_nivel=2, nivel_maximo=4)

    logro_actualizado, movimiento = agregar_puntos(
        logro.id, puntos=2, comentario="Termine el capitulo de modelos."
    )

    assert logro_actualizado.puntos_actuales == 2
    assert logro_actualizado.nivel_actual == 2
    assert movimiento.puntos_antes == 0
    assert movimiento.puntos_despues == 2
    assert movimiento.nivel_anterior == 1
    assert movimiento.nivel_nuevo == 2
    assert movimiento.subio_de_nivel is True
    assert movimiento.comentario == "Termine el capitulo de modelos."


def test_nivel_maximo_no_impide_acumular_puntos(session):
    categoria = crear_categoria("Finanzas")
    logro = crear_logro("Ahorrar", categoria.id, puntos_por_nivel=10, nivel_maximo=2)

    logro_actualizado, _ = agregar_puntos(logro.id, puntos=100)

    assert logro_actualizado.puntos_actuales == 100
    assert logro_actualizado.nivel_actual == 2


def test_no_agrega_puntos_a_logros_no_activos(session):
    categoria = crear_categoria("Personal")
    logro = crear_logro("Meditar", categoria.id)
    archivar_logro(logro.id)

    with pytest.raises(ValidationError):
        agregar_puntos(logro.id)


def test_archivar_categoria_exige_logros_archivados(session):
    categoria = crear_categoria("Negocios")
    logro = crear_logro("Crear propuesta", categoria.id)

    with pytest.raises(BusinessRuleError):
        archivar_categoria(categoria.id)

    archivar_logro(logro.id)
    categoria_archivada = archivar_categoria(categoria.id)

    assert categoria_archivada.estado == Categoria.ESTADO_ARCHIVADO


def test_listar_logros_filtra_y_ordena(session):
    categoria = crear_categoria("General")
    crear_logro("B", categoria.id)
    crear_logro("A", categoria.id)

    nombres = [logro.nombre for logro in listar_logros(estado=Logro.ESTADO_ACTIVO)]

    assert nombres == ["A", "B"]
