from models.historial import Historial


def listar_historial(logro_id=None):
    query = Historial.query
    if logro_id is not None:
        query = query.filter(Historial.logro_id == logro_id)
    return query.order_by(Historial.fecha.desc(), Historial.hora.desc()).all()
