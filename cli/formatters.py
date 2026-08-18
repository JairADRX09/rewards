def formatear_categoria(categoria):
    return f"{categoria.id}. {categoria.nombre} [{categoria.estado}]"


def formatear_logro(logro):
    return (
        f"{logro.id}. {logro.nombre} | nivel {logro.nivel_actual}/"
        f"{logro.nivel_maximo} | {logro.puntos_actuales} pts | {logro.estado}"
    )


def formatear_historial(movimiento):
    comentario = movimiento.comentario or "Sin comentario"
    return (
        f"{movimiento.fecha} {movimiento.hora} | logro {movimiento.logro_id} | "
        f"+{movimiento.puntos_agregados} | {comentario}"
    )
