from . import db

class Equipo(db.Model):
    __tablename__ = "equipos"
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False, unique=True)
    puntos = db.Column(db.Integer, default=0, nullable=False)

    def registrar_resultado(self, resultado: str):
        """Actualiza puntos según 'gana', 'empata', 'pierde'."""
        if resultado == "gana":
            self.puntos += 3
        elif resultado == "empata":
            self.puntos += 1
        elif resultado == "pierde":
            self.puntos += 0
        else:
            raise ValueError("Resultado inválido: use 'gana'|'empata'|'pierde'")
