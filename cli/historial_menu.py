from cli.formatters import formatear_historial
from services.historial_service import listar_historial


def mostrar_historial(logro_id=None, output=print):
    movimientos = listar_historial(logro_id=logro_id)
    if not movimientos:
        output("No hay historial para mostrar.")
        return []
    for movimiento in movimientos:
        output(formatear_historial(movimiento))
    return movimientos
