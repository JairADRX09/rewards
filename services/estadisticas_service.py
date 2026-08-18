from sqlalchemy import func

from extensions import db
from models.categoria import Categoria
from models.logro import Logro


def obtener_estadisticas():
    total_logros = Logro.query.count()
    total_categorias = Categoria.query.count()
    puntos_acumulados = db.session.query(func.coalesce(func.sum(Logro.puntos_actuales), 0)).scalar()
    nivel_promedio = db.session.query(func.coalesce(func.avg(Logro.nivel_actual), 0)).scalar()
    logro_mayor_nivel = Logro.query.order_by(Logro.nivel_actual.desc()).first()
    logro_mas_puntos = Logro.query.order_by(Logro.puntos_actuales.desc()).first()
    ultimo_logro_actualizado = Logro.query.order_by(Logro.fecha_actualizacion.desc()).first()

    return {
        "total_logros": total_logros,
        "total_categorias": total_categorias,
        "puntos_acumulados": puntos_acumulados,
        "nivel_promedio": float(nivel_promedio),
        "logro_mayor_nivel": logro_mayor_nivel,
        "logro_mas_puntos": logro_mas_puntos,
        "ultimo_logro_actualizado": ultimo_logro_actualizado,
    }
