from datetime import date

from extensions import db
from utils.time import utc_time


class Historial(db.Model):
    __tablename__ = "historial"

    id = db.Column(db.Integer, primary_key=True)
    logro_id = db.Column(db.Integer, db.ForeignKey("logros.id"), nullable=False, index=True)
    fecha = db.Column(db.Date, nullable=False, default=date.today)
    hora = db.Column(db.Time, nullable=False, default=utc_time)
    puntos_agregados = db.Column(db.Integer, nullable=False)
    comentario = db.Column(db.Text, nullable=True)
    puntos_antes = db.Column(db.Integer, nullable=False)
    puntos_despues = db.Column(db.Integer, nullable=False)
    nivel_anterior = db.Column(db.Integer, nullable=False)
    nivel_nuevo = db.Column(db.Integer, nullable=False)
    subio_de_nivel = db.Column(db.Boolean, nullable=False, default=False)

    logro = db.relationship("Logro", back_populates="historial")

    def __repr__(self):
        return f"<Historial id={self.id} logro_id={self.logro_id} puntos={self.puntos_agregados}>"
