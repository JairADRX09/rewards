from extensions import db
from models.categoria import Categoria
from models.historial import Historial
from models.logro import Logro
from services.categorias_service import resolver_categoria_activa
from services.exceptions import NotFoundError, ValidationError
from services.niveles_service import calcular_nivel


ORDENES_VALIDOS = {
    "nombre": Logro.nombre.asc,
    "nivel": Logro.nivel_actual.desc,
    "fecha": Logro.fecha_creacion.desc,
    "puntos": Logro.puntos_actuales.desc,
}


def _normalizar_nombre(nombre):
    return (nombre or "").strip()


def _obtener_logro(logro_id):
    logro = db.session.get(Logro, logro_id)
    if logro is None:
        raise NotFoundError("El logro no existe.")
    return logro


def resolver_logro_activo(identificador):
    valor = str(identificador or "").strip()
    if not valor:
        raise ValidationError("Debes indicar un logro.")

    if valor.isdigit():
        logro = _obtener_logro(int(valor))
    else:
        logro = Logro.query.filter(
            db.func.lower(Logro.nombre) == valor.lower(),
            Logro.estado == Logro.ESTADO_ACTIVO,
        ).first()
        if logro is None:
            raise NotFoundError("El logro no existe.")

    if logro.estado != Logro.ESTADO_ACTIVO:
        raise ValidationError("Solo se puede usar esta accion con logros activos.")
    return logro


def _validar_categoria_activa(categoria_id):
    categoria = db.session.get(Categoria, categoria_id)
    if categoria is None:
        raise ValidationError("La categoria indicada no existe.")
    if categoria.estado != Categoria.ESTADO_ACTIVO:
        raise ValidationError("La categoria indicada no esta activa.")
    return categoria


def crear_logro(
    nombre,
    categoria_id,
    descripcion=None,
    puntos_por_nivel=10,
    nivel_maximo=10,
    estado=Logro.ESTADO_ACTIVO,
):
    nombre_limpio = _normalizar_nombre(nombre)
    if not nombre_limpio:
        raise ValidationError("El nombre del logro es obligatorio.")
    if puntos_por_nivel <= 0:
        raise ValidationError("Los puntos por nivel deben ser mayores que cero.")
    if nivel_maximo < 1:
        raise ValidationError("El nivel maximo debe ser mayor o igual que uno.")
    if estado not in Logro.ESTADOS_VALIDOS:
        raise ValidationError("El estado del logro no es valido.")

    _validar_categoria_activa(categoria_id)
    nivel_inicial = calcular_nivel(0, puntos_por_nivel, nivel_maximo)
    logro = Logro(
        nombre=nombre_limpio,
        descripcion=descripcion,
        categoria_id=categoria_id,
        puntos_por_nivel=puntos_por_nivel,
        nivel_maximo=nivel_maximo,
        nivel_actual=nivel_inicial,
        estado=estado,
    )
    db.session.add(logro)
    db.session.commit()
    return logro


def crear_logro_con_categoria(
    nombre,
    categoria,
    descripcion=None,
    puntos_por_nivel=10,
    nivel_maximo=10,
    estado=Logro.ESTADO_ACTIVO,
):
    categoria_resuelta = resolver_categoria_activa(categoria)
    return crear_logro(
        nombre=nombre,
        categoria_id=categoria_resuelta.id,
        descripcion=descripcion,
        puntos_por_nivel=puntos_por_nivel,
        nivel_maximo=nivel_maximo,
        estado=estado,
    )


def editar_logro(logro_id, **cambios):
    logro = _obtener_logro(logro_id)

    if "nombre" in cambios:
        nombre_limpio = _normalizar_nombre(cambios["nombre"])
        if not nombre_limpio:
            raise ValidationError("El nombre del logro es obligatorio.")
        logro.nombre = nombre_limpio

    if "descripcion" in cambios:
        logro.descripcion = cambios["descripcion"]

    if "categoria_id" in cambios:
        _validar_categoria_activa(cambios["categoria_id"])
        logro.categoria_id = cambios["categoria_id"]

    if "puntos_por_nivel" in cambios:
        if cambios["puntos_por_nivel"] <= 0:
            raise ValidationError("Los puntos por nivel deben ser mayores que cero.")
        logro.puntos_por_nivel = cambios["puntos_por_nivel"]

    if "nivel_maximo" in cambios:
        if cambios["nivel_maximo"] < 1:
            raise ValidationError("El nivel maximo debe ser mayor o igual que uno.")
        logro.nivel_maximo = cambios["nivel_maximo"]

    if "estado" in cambios:
        if cambios["estado"] not in Logro.ESTADOS_VALIDOS:
            raise ValidationError("El estado del logro no es valido.")
        logro.estado = cambios["estado"]

    logro.nivel_actual = calcular_nivel(
        logro.puntos_actuales, logro.puntos_por_nivel, logro.nivel_maximo
    )
    db.session.commit()
    return logro


def listar_logros(estado=None, categoria_id=None, ordenar_por="nombre"):
    query = Logro.query
    if estado is not None:
        if estado not in Logro.ESTADOS_VALIDOS:
            raise ValidationError("El estado del logro no es valido.")
        query = query.filter(Logro.estado == estado)
    if categoria_id is not None:
        query = query.filter(Logro.categoria_id == categoria_id)
    if ordenar_por not in ORDENES_VALIDOS:
        raise ValidationError("El orden indicado no es valido.")
    return query.order_by(ORDENES_VALIDOS[ordenar_por]()).all()


def buscar_logros(texto, estado=None):
    termino = f"%{(texto or '').strip()}%"
    query = Logro.query.filter(Logro.nombre.ilike(termino))
    if estado is not None:
        if estado not in Logro.ESTADOS_VALIDOS:
            raise ValidationError("El estado del logro no es valido.")
        query = query.filter(Logro.estado == estado)
    return query.order_by(Logro.nombre.asc()).all()


def archivar_logro(logro_id):
    logro = _obtener_logro(logro_id)
    logro.estado = Logro.ESTADO_ARCHIVADO
    db.session.commit()
    return logro


def agregar_puntos(logro_id, puntos=1, comentario=None):
    if puntos <= 0:
        raise ValidationError("Los puntos agregados deben ser mayores que cero.")

    logro = _obtener_logro(logro_id)
    if logro.estado != Logro.ESTADO_ACTIVO:
        raise ValidationError("Solo se puede agregar progreso a logros activos.")

    puntos_antes = logro.puntos_actuales
    nivel_anterior = logro.nivel_actual
    puntos_despues = puntos_antes + puntos
    nivel_nuevo = calcular_nivel(
        puntos_despues, logro.puntos_por_nivel, logro.nivel_maximo
    )

    logro.puntos_actuales = puntos_despues
    logro.nivel_actual = nivel_nuevo
    movimiento = Historial(
        logro=logro,
        puntos_agregados=puntos,
        comentario=(comentario or "").strip() or None,
        puntos_antes=puntos_antes,
        puntos_despues=puntos_despues,
        nivel_anterior=nivel_anterior,
        nivel_nuevo=nivel_nuevo,
        subio_de_nivel=nivel_nuevo > nivel_anterior,
    )
    db.session.add(movimiento)
    db.session.commit()
    return logro, movimiento


def agregar_puntos_por_identificador(identificador, puntos=1, comentario=None):
    logro = resolver_logro_activo(identificador)
    return agregar_puntos(logro.id, puntos=puntos, comentario=comentario)
