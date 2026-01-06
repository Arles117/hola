from flask import Blueprint, render_template, request, redirect, url_for, flash
from . import db
from .models import Equipo
from .forms import TeamForm
import random

bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    equipos = Equipo.query.order_by(Equipo.puntos.desc(), Equipo.nombre).all()
    return render_template("index.html", equipos=equipos)

@bp.route("/add", methods=["GET", "POST"])
def add_team():
    if request.method == "POST":
        nombre = request.form.get("nombre", "")
        try:
            form = TeamForm(nombre)
            nombre_val = form.validar()
            if Equipo.query.filter_by(nombre=nombre_val).first():
                flash("Ya existe un equipo con ese nombre", "warning")
                return redirect(url_for("main.add_team"))
            else:
                nuevo = Equipo(nombre=nombre_val)
                db.session.add(nuevo)
                db.session.commit()
                flash(f"Equipo '{nombre_val}' agregado.", "success")
                return redirect(url_for("main.index"))
        except ValueError as e:
            flash(str(e), "danger")
            return redirect(url_for("main.add_team"))
    return render_template("add_team.html")

@bp.route("/play", methods=["GET", "POST"])
def play_match():
    equipos = Equipo.query.order_by(Equipo.nombre).all()
    if request.method == "POST":
        id1 = request.form.get("equipo1")
        id2 = request.form.get("equipo2")

        if id1 == id2:
            flash("No se puede jugar un equipo contra sí mismo", "danger")
            return redirect(url_for("main.play_match"))

        equipo1 = Equipo.query.get(int(id1))
        equipo2 = Equipo.query.get(int(id2))

        if not equipo1 or not equipo2:
            flash("Selección inválida", "danger")
            return redirect(url_for("main.play_match"))

        modo = request.form.get("modo", "aleatorio")
        if modo == "aleatorio":
            resultado = random.choice(["gana1", "gana2", "empate"])
        else:
            resultado = request.form.get("resultado")

        if resultado == "gana1":
            equipo1.registrar_resultado("gana")
            equipo2.registrar_resultado("pierde")
            msg = f"{equipo1.nombre} gana a {equipo2.nombre}"
        elif resultado == "gana2":
            equipo2.registrar_resultado("gana")
            equipo1.registrar_resultado("pierde")
            msg = f"{equipo2.nombre} gana a {equipo1.nombre}"
        elif resultado == "empate":
            equipo1.registrar_resultado("empata")
            equipo2.registrar_resultado("empata")
            msg = f"{equipo1.nombre} empata con {equipo2.nombre}"
        else:
            flash("Resultado inválido", "danger")
            return redirect(url_for("main.play_match"))

        db.session.commit()
        flash(msg, "success")
        return redirect(url_for("main.index"))
    return render_template("play_match.html", equipos=equipos)

@bp.route("/standings")
def standings():
    equipos = Equipo.query.order_by(Equipo.puntos.desc(), Equipo.nombre).all()
    return render_template("standings.html", equipos=equipos)
