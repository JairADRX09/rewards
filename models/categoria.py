from extensions import db
from utils.time import utc_now


class Categoria(db.Model):
    __tablename__ = "categorias"

    ESTADO_ACTIVO = "ACTIVO"
    ESTADO_ARCHIVADO = "ARCHIVADO"
    ESTADOS_VALIDOS = {ESTADO_ACTIVO, ESTADO_ARCHIVADO}

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False, unique=True, index=True)
    descripcion = db.Column(db.Text, nullable=True)
    estado = db.Column(db.String(20), nullable=False, default=ESTADO_ACTIVO)
    fecha_creacion = db.Column(db.DateTime, nullable=False, default=utc_now)

    logros = db.relationship("Logro", back_populates="categoria", lazy="select")

    def __repr__(self):
        return f"<Categoria id={self.id} nombre={self.nombre!r}>"
