from services.estadisticas_service import obtener_estadisticas


def _nombre_o_guion(logro):
    return logro.nombre if logro else "-"


def mostrar_estadisticas(output=print):
    estadisticas = obtener_estadisticas()
    output("===== ESTADISTICAS =====")
    output(f"Total de logros: {estadisticas['total_logros']}")
    output(f"Total de categorias: {estadisticas['total_categorias']}")
    output(f"Puntos acumulados: {estadisticas['puntos_acumulados']}")
    output(f"Nivel promedio: {estadisticas['nivel_promedio']:.2f}")
    output(f"Logro con mayor nivel: {_nombre_o_guion(estadisticas['logro_mayor_nivel'])}")
    output(f"Logro con mas puntos: {_nombre_o_guion(estadisticas['logro_mas_puntos'])}")
    output(
        "Ultimo logro actualizado: "
        f"{_nombre_o_guion(estadisticas['ultimo_logro_actualizado'])}"
    )
    return estadisticas
