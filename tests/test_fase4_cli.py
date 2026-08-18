import pytest

from cli.categorias_menu import (
    mostrar_categorias,
    pedir_archivar_categoria,
    pedir_buscar_categorias,
)
from cli.app_cli import ejecutar_cli
from cli.estadisticas_menu import mostrar_estadisticas
from cli.input_utils import confirmar, pedir_entero
from cli.logros_menu import (
    mostrar_logros,
    pedir_agregar_puntos,
    pedir_buscar_logros,
    pedir_crear_logro,
)
from cli.menu import pedir_opcion_principal
from cli.notificaciones import notificar_subida_nivel
from models.logro import Logro
from services.categorias_service import crear_categoria
from services.logros_service import crear_logro


def _input_respuestas(respuestas):
    valores = iter(respuestas)
    return lambda _: next(valores)


def test_pedir_entero_valida_y_usa_default():
    assert pedir_entero("Numero: ", default=7, input_func=_input_respuestas([""])) == 7
    with pytest.raises(ValueError):
        pedir_entero("Numero: ", input_func=_input_respuestas(["abc"]))


def test_confirmar_acepta_respuestas_positivas():
    assert confirmar("Confirmar", input_func=_input_respuestas(["s"])) is True
    assert confirmar("Confirmar", input_func=_input_respuestas(["no"])) is False


def test_menu_principal_rechaza_opcion_invalida():
    with pytest.raises(ValueError):
        pedir_opcion_principal(input_func=_input_respuestas(["99"]))


def test_cli_muestra_logros_y_busca_por_nombre(session):
    categoria = crear_categoria("Programacion")
    crear_logro("SQLAlchemy", categoria.id)
    crear_logro("Flask", categoria.id)
    salida = []

    resultados = pedir_buscar_logros(
        input_func=_input_respuestas(["sql"]), output=salida.append
    )

    assert [logro.nombre for logro in resultados] == ["SQLAlchemy"]
    assert any("SQLAlchemy" in linea for linea in salida)


def test_cli_crea_logro_usando_nombre_de_categoria(session):
    crear_categoria("Estudio")
    salida = []

    logro = pedir_crear_logro(
        input_func=_input_respuestas(
            ["Estudiar 30 minutos", "Estudio", "Sesion completa", "2", "3"]
        ),
        output=salida.append,
    )

    assert logro.nombre == "Estudiar 30 minutos"
    assert logro.categoria.nombre == "Estudio"
    assert logro.puntos_por_nivel == 2
    assert any("Categorias disponibles:" in linea for linea in salida)


def test_cli_agregar_puntos_muestra_notificacion_si_sube_de_nivel(monkeypatch, session):
    categoria = crear_categoria("Estudio")
    logro = crear_logro("Practicar", categoria.id, puntos_por_nivel=2)
    salida = []
    monkeypatch.setattr("cli.logros_menu.notificar_subida_nivel", lambda logro, output: output("SUBIO"))

    logro_actualizado, movimiento = pedir_agregar_puntos(
        input_func=_input_respuestas([str(logro.id), "2", "Practica diaria"]),
        output=salida.append,
    )

    assert logro_actualizado.nivel_actual == 2
    assert movimiento.subio_de_nivel is True
    assert "SUBIO" in salida


def test_cli_agrega_puntos_usando_nombre_de_logro(session):
    categoria = crear_categoria("Estudio")
    crear_logro("Estudiar 30 minutos", categoria.id, puntos_por_nivel=2)
    salida = []

    resultado = pedir_agregar_puntos(
        input_func=_input_respuestas(
            ["Estudiar 30 minutos", "1", "Estudie sin distracciones"]
        ),
        output=salida.append,
    )

    logro, movimiento = resultado
    assert logro.puntos_actuales == 1
    assert movimiento.comentario == "Estudie sin distracciones"
    assert any("Logros activos:" in linea for linea in salida)


def test_cli_lista_categorias_y_archiva_con_confirmacion(session):
    categoria = crear_categoria("Lectura")
    salida = []

    mostrar_categorias(output=salida.append)
    archivada = pedir_archivar_categoria(
        input_func=_input_respuestas([str(categoria.id), "s"]), output=salida.append
    )

    assert any("Lectura" in linea for linea in salida)
    assert archivada.estado == "ARCHIVADO"
    assert "Categoria archivada." in salida


def test_cli_busca_categorias(session):
    crear_categoria("Salud")
    crear_categoria("Finanzas")
    salida = []

    resultados = pedir_buscar_categorias(
        input_func=_input_respuestas(["sal"]), output=salida.append
    )

    assert [categoria.nombre for categoria in resultados] == ["Salud"]
    assert any("Salud" in linea for linea in salida)


def test_cli_muestra_estadisticas(session):
    categoria = crear_categoria("General")
    crear_logro("Constancia", categoria.id)
    salida = []

    estadisticas = mostrar_estadisticas(output=salida.append)

    assert estadisticas["total_logros"] == 1
    assert any("Total de logros: 1" in linea for linea in salida)


def test_notificacion_de_nivel_no_rompe_si_falla_sonido(session):
    class LogroFalso:
        nombre = "Prueba"
        nivel_actual = 3

    salida = []

    resultado = notificar_subida_nivel(
        LogroFalso(), output=salida.append, sound_player=lambda: (_ for _ in ()).throw(RuntimeError())
    )

    assert resultado is False
    assert any("SUBISTE AL NIVEL 3" in linea for linea in salida)


def test_mostrar_logros_mensaje_vacio():
    salida = []

    resultados = mostrar_logros(logros=[], output=salida.append)

    assert resultados == []
    assert salida == ["No hay logros para mostrar."]


def test_cli_principal_sale_con_mensaje(session):
    salida = []

    ejecutar_cli(input_func=_input_respuestas(["6"]), output=salida.append)

    assert "Hasta luego." in salida


def test_cli_principal_maneja_errores_y_continua(session):
    salida = []

    ejecutar_cli(input_func=_input_respuestas(["99", "6"]), output=salida.append)

    assert any(linea.startswith("Error:") for linea in salida)
    assert "Hasta luego." in salida


def test_cli_principal_flujo_crear_logro_listar_y_agregar_punto(session):
    salida = []

    ejecutar_cli(
        input_func=_input_respuestas(
            [
                "2",
                "1",
                "Estudio",
                "Tiempo de estudio",
                "5",
                "1",
                "1",
                "Estudiar 30 minutos",
                "Estudio",
                "Sesion completa",
                "2",
                "3",
                "2",
                "4",
                "Estudiar 30 minutos",
                "1",
                "Repase Flask",
                "6",
                "6",
            ]
        ),
        output=salida.append,
    )

    assert any("Categoria creada:" in linea for linea in salida)
    assert any("Logro creado:" in linea for linea in salida)
    assert any("Estudiar 30 minutos" in linea for linea in salida)
    assert any("Progreso registrado." in linea for linea in salida)
