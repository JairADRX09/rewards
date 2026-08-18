from cli.categorias_menu import (
    mostrar_categorias,
    pedir_archivar_categoria,
    pedir_buscar_categorias,
    pedir_crear_categoria,
)
from cli.estadisticas_menu import mostrar_estadisticas
from cli.historial_menu import mostrar_historial
from cli.input_utils import pedir_entero
from cli.logros_menu import (
    mostrar_logros,
    pedir_agregar_puntos,
    pedir_archivar_logro,
    pedir_buscar_logros,
    pedir_crear_logro,
)
from cli.menu import mostrar_menu_principal, pedir_opcion_principal
from services.exceptions import RewardsError


def _mostrar_menu_logros(output):
    output("===== LOGROS =====")
    output("1. Crear logro")
    output("2. Listar logros")
    output("3. Buscar logro")
    output("4. Agregar puntos")
    output("5. Archivar logro")
    output("6. Volver")


def _mostrar_menu_categorias(output):
    output("===== CATEGORIAS =====")
    output("1. Crear categoria")
    output("2. Listar categorias")
    output("3. Buscar categoria")
    output("4. Archivar categoria")
    output("5. Volver")


def _ejecutar_logros(input_func, output):
    while True:
        _mostrar_menu_logros(output)
        opcion = pedir_entero("> ", input_func=input_func)
        if opcion == 1:
            logro = pedir_crear_logro(input_func=input_func, output=output)
            if logro is not None:
                output(f"Logro creado: {logro.id}. {logro.nombre}")
        elif opcion == 2:
            mostrar_logros(output=output)
        elif opcion == 3:
            pedir_buscar_logros(input_func=input_func, output=output)
        elif opcion == 4:
            pedir_agregar_puntos(input_func=input_func, output=output)
        elif opcion == 5:
            pedir_archivar_logro(input_func=input_func, output=output)
        elif opcion == 6:
            return
        else:
            raise ValueError("Opcion no valida.")


def _ejecutar_categorias(input_func, output):
    while True:
        _mostrar_menu_categorias(output)
        opcion = pedir_entero("> ", input_func=input_func)
        if opcion == 1:
            categoria = pedir_crear_categoria(input_func=input_func, output=output)
            output(f"Categoria creada: {categoria.id}. {categoria.nombre}")
        elif opcion == 2:
            mostrar_categorias(output=output)
        elif opcion == 3:
            pedir_buscar_categorias(input_func=input_func, output=output)
        elif opcion == 4:
            pedir_archivar_categoria(input_func=input_func, output=output)
        elif opcion == 5:
            return
        else:
            raise ValueError("Opcion no valida.")


def ejecutar_cli(input_func=input, output=print):
    while True:
        try:
            mostrar_menu_principal(output=output)
            opcion = pedir_opcion_principal(input_func=input_func)
            if opcion == 1:
                _ejecutar_logros(input_func, output)
            elif opcion == 2:
                _ejecutar_categorias(input_func, output)
            elif opcion == 3:
                mostrar_historial(output=output)
            elif opcion == 4:
                mostrar_estadisticas(output=output)
            elif opcion == 5:
                output("Configuracion no disponible en esta fase.")
            elif opcion == 6:
                output("Hasta luego.")
                return
        except (RewardsError, ValueError) as exc:
            output(f"Error: {exc}")
