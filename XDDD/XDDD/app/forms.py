from dataclasses import dataclass

@dataclass
class TeamForm:
    nombre: str

    def validar(self):
        if not isinstance(self.nombre, str) or not self.nombre.strip():
            raise ValueError("El nombre del equipo no puede estar vacío")
        if len(self.nombre.strip()) > 100:
            raise ValueError("Nombre demasiado largo (máx 100 caracteres)")
        return self.nombre.strip()
