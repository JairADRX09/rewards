from extensions import db
from models.categoria import Categoria
from models.logro import Logro
from services.exceptions import BusinessRuleError, NotFoundError, ValidationError


def _normalizar_nombre(nombre):
    return (nombre or "").strip()


def _obtener_categoria(categoria_id):
    categoria = db.session.get(Categoria, categoria_id)
    if categoria is None:
        raise NotFoundError("La categoria no existe.")
    return categoria


def resolver_categoria_activa(identificador):
    valor = str(identificador or "").strip()
    if not valor:
        raise ValidationError("Debes indicar una categoria.")

    if valor.isdigit():
        categoria = _obtener_categoria(int(valor))
    else:
        categoria = Categoria.query.filter(
            db.func.lower(Categoria.nombre) == valor.lower()
        ).first()
        if categoria is None:
            raise NotFoundError("La categoria no existe.")

    if categoria.estado != Categoria.ESTADO_ACTIVO:
        raise ValidationError("La categoria indicada no esta activa.")
    return categoria


def crear_categoria(nombre, descripcion=None):
    nombre_limpio = _normalizar_nombre(nombre)
    if not nombre_limpio:
        raise ValidationError("El nombre de la categoria es obligatorio.")

    existente = Categoria.query.filter(
        db.func.lower(Categoria.nombre) == nombre_limpio.lower()
    ).first()
    if existente:
        raise ValidationError("Ya existe una categoria con ese nombre.")

    categoria = Categoria(nombre=nombre_limpio, descripcion=descripcion)
    db.session.add(categoria)
    db.session.commit()
    return categoria


def editar_categoria(categoria_id, nombre=None, descripcion=None):
    categoria = _obtener_categoria(categoria_id)

    if nombre is not None:
        nombre_limpio = _normalizar_nombre(nombre)
        if not nombre_limpio:
            raise ValidationError("El nombre de la categoria es obligatorio.")
        duplicada = Categoria.query.filter(
            Categoria.id != categoria.id,
            db.func.lower(Categoria.nombre) == nombre_limpio.lower(),
        ).first()
        if duplicada:
            raise ValidationError("Ya existe una categoria con ese nombre.")
        categoria.nombre = nombre_limpio

    if descripcion is not None:
        categoria.descripcion = descripcion

    db.session.commit()
    return categoria


def listar_categorias(incluir_archivadas=False):
    query = Categoria.query
    if not incluir_archivadas:
        query = query.filter(Categoria.estado == Categoria.ESTADO_ACTIVO)
    return query.order_by(Categoria.nombre.asc()).all()


def buscar_categorias(texto, incluir_archivadas=False):
    termino = f"%{(texto or '').strip()}%"
    query = Categoria.query.filter(Categoria.nombre.ilike(termino))
    if not incluir_archivadas:
        query = query.filter(Categoria.estado == Categoria.ESTADO_ACTIVO)
    return query.order_by(Categoria.nombre.asc()).all()


def archivar_categoria(categoria_id):
    categoria = _obtener_categoria(categoria_id)
    logros_no_archivados = Logro.query.filter(
        Logro.categoria_id == categoria.id,
        Logro.estado != Logro.ESTADO_ARCHIVADO,
    ).count()
    if logros_no_archivados:
        raise BusinessRuleError(
            "No se puede archivar una categoria con logros no archivados."
        )

    categoria.estado = Categoria.ESTADO_ARCHIVADO
    db.session.commit()
    return categoria
