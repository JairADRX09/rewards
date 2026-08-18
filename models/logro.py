from extensions import db
from utils.time import utc_now


class Logro(db.Model):
    __tablename__ = "logros"

    ESTADO_ACTIVO = "ACTIVO"
    ESTADO_INACTIVO = "INACTIVO"
    ESTADO_ARCHIVADO = "ARCHIVADO"
    ESTADOS_VALIDOS = {ESTADO_ACTIVO, ESTADO_INACTIVO, ESTADO_ARCHIVADO}

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(150), nullable=False, index=True)
    descripcion = db.Column(db.Text, nullable=True)
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"), nullable=False)
    puntos_actuales = db.Column(db.Integer, nullable=False, default=0)
    nivel_actual = db.Column(db.Integer, nullable=False, default=1)
    puntos_por_nivel = db.Column(db.Integer, nullable=False, default=10)
    nivel_maximo = db.Column(db.Integer, nullable=False, default=10)
    estado = db.Column(db.String(20), nullable=False, default=ESTADO_ACTIVO, index=True)
    fecha_creacion = db.Column(db.DateTime, nullable=False, default=utc_now)
    fecha_actualizacion = db.Column(
        db.DateTime, nullable=False, default=utc_now, onupdate=utc_now
    )

    categoria = db.relationship("Categoria", back_populates="logros")
    historial = db.relationship("Historial", back_populates="logro", lazy="select")

    def __repr__(self):
        return f"<Logro id={self.id} nombre={self.nombre!r} nivel={self.nivel_actual}>"
