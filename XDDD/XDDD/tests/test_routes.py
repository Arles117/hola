from app.models import Equipo
from app import db

def test_add_team_and_index(client):
    resp = client.post("/add", data={"nombre": "TestTeam"}, follow_redirects=True)
    assert b"Equipo 'TestTeam' agregado." in resp.data or b"agregado" in resp.data
    resp2 = client.get("/")
    assert b"TestTeam" in resp2.data

def test_play_match_requires_teams(client):
    # sin equipos, play mostrará mensaje de necesitar más equipos
    resp = client.get("/play")
    assert b"Necesitas al menos 2 equipos" in resp.data or b"Necesitas" in resp.data

def test_full_flow(client):
    client.post("/add", data={"nombre": "A"}, follow_redirects=True)
    client.post("/add", data={"nombre": "B"}, follow_redirects=True)
    # jugar aleatorio
    resp = client.post("/play", data={"equipo1": "1", "equipo2": "2", "modo": "aleatorio"}, follow_redirects=True)
    assert resp.status_code == 200
    # clasificación disponible
    resp2 = client.get("/standings")
    assert resp2.status_code == 200
