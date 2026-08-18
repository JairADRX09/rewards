from cli.formatters import formatear_categoria
from cli.input_utils import confirmar, pedir_entero, pedir_texto
from services.categorias_service import (
    archivar_categoria,
    buscar_categorias,
    crear_categoria,
    listar_categorias,
)


def pedir_crear_categoria(input_func=input, output=print):
    nombre = pedir_texto("Nombre de la categoria: ", input_func=input_func)
    descripcion = pedir_texto("Descripcion: ", input_func=input_func)
    output("Creando categoria...")
    return crear_categoria(nombre=nombre, descripcion=descripcion)


def mostrar_categorias(categorias=None, output=print, incluir_archivadas=False):
    resultados = (
        categorias
        if categorias is not None
        else listar_categorias(incluir_archivadas=incluir_archivadas)
    )
    if not resultados:
        output("No hay categorias para mostrar.")
        return []
    for categoria in resultados:
        output(formatear_categoria(categoria))
    return resultados


def pedir_buscar_categorias(input_func=input, output=print):
    texto = pedir_texto("Buscar categoria: ", input_func=input_func)
    resultados = buscar_categorias(texto)
    return mostrar_categorias(resultados, output=output)


def pedir_archivar_categoria(input_func=input, output=print):
    categoria_id = pedir_entero("ID de la categoria a archivar: ", input_func=input_func)
    if not confirmar("Confirmas archivar esta categoria?", input_func=input_func):
        output("Operacion cancelada.")
        return None
    categoria = archivar_categoria(categoria_id)
    output("Categoria archivada.")
    return categoria
