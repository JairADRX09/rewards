from cli.formatters import formatear_categoria, formatear_logro
from cli.input_utils import confirmar, pedir_entero, pedir_texto
from cli.notificaciones import notificar_subida_nivel
from services.categorias_service import listar_categorias
from services.logros_service import (
    agregar_puntos_por_identificador,
    archivar_logro,
    buscar_logros,
    crear_logro_con_categoria,
    listar_logros,
)


def pedir_crear_logro(input_func=input, output=print):
    categorias = listar_categorias()
    if not categorias:
        output("Primero crea una categoria activa.")
        return None

    output("Categorias disponibles:")
    for categoria in categorias:
        output(formatear_categoria(categoria))

    nombre = pedir_texto("Nombre del logro: ", input_func=input_func)
    categoria = pedir_texto("Categoria (ID o nombre): ", input_func=input_func)
    descripcion = pedir_texto("Descripcion: ", input_func=input_func)
    puntos_por_nivel = pedir_entero(
        "Puntos por nivel [10]: ", default=10, input_func=input_func
    )
    nivel_maximo = pedir_entero("Nivel maximo [10]: ", default=10, input_func=input_func)
    output("Creando logro...")
    return crear_logro_con_categoria(
        nombre=nombre,
        categoria=categoria,
        descripcion=descripcion,
        puntos_por_nivel=puntos_por_nivel,
        nivel_maximo=nivel_maximo,
    )


def pedir_agregar_puntos(input_func=input, output=print):
    logros = listar_logros(estado="ACTIVO")
    if not logros:
        output("No hay logros activos. Crea un logro antes de agregar puntos.")
        return None

    output("Logros activos:")
    for logro in logros:
        output(formatear_logro(logro))

    logro = pedir_texto("Logro (ID o nombre): ", input_func=input_func)
    puntos = pedir_entero("Puntos a agregar [1]: ", default=1, input_func=input_func)
    comentario = pedir_texto("Describe que hiciste: ", input_func=input_func)
    logro, movimiento = agregar_puntos_por_identificador(
        logro, puntos=puntos, comentario=comentario
    )
    if movimiento.subio_de_nivel:
        notificar_subida_nivel(logro, output=output)
    else:
        output("Progreso registrado.")
    return logro, movimiento


def mostrar_logros(logros=None, output=print, **filtros):
    resultados = logros if logros is not None else listar_logros(**filtros)
    if not resultados:
        output("No hay logros para mostrar.")
        return []
    for logro in resultados:
        output(formatear_logro(logro))
    return resultados


def pedir_buscar_logros(input_func=input, output=print):
    texto = pedir_texto("Buscar logro: ", input_func=input_func)
    resultados = buscar_logros(texto)
    return mostrar_logros(resultados, output=output)


def pedir_archivar_logro(input_func=input, output=print):
    logro_id = pedir_entero("ID del logro a archivar: ", input_func=input_func)
    if not confirmar("Confirmas archivar este logro?", input_func=input_func):
        output("Operacion cancelada.")
        return None
    logro = archivar_logro(logro_id)
    output("Logro archivado.")
    return logro
