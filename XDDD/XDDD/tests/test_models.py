from app.models import Equipo

def test_registrar_resultado():
    e = Equipo(nombre="Prueba")
    assert e.puntos == 0
    e.registrar_resultado("gana")
    assert e.puntos == 3
    e.registrar_resultado("empata")
    assert e.puntos == 4
