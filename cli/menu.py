from cli.input_utils import pedir_entero


OPCIONES_PRINCIPALES = {
    1: "Logros (crear, listar, agregar puntos)",
    2: "Categorias (crear, listar, buscar)",
    3: "Historial",
    4: "Estadisticas",
    5: "Configuracion",
    6: "Salir",
}


def mostrar_menu_principal(output=print):
    output("==============================")
    output(" SISTEMA DE LOGROS")
    output("==============================")
    for numero, texto in OPCIONES_PRINCIPALES.items():
        output(f"{numero}. {texto}")


def pedir_opcion_principal(input_func=input):
    opcion = pedir_entero("> ", input_func=input_func)
    if opcion not in OPCIONES_PRINCIPALES:
        raise ValueError("Opcion no valida.")
    return opcion
