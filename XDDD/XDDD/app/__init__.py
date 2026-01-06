from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()

def create_app(test_config=None):
    app = Flask(__name__, static_folder="static", template_folder="templates")
    app.config["SECRET_KEY"] = "change-this-secret-in-production"
    # DB simple SQLite local
    app.config["SQLALCHEMY_DATABASE_URI"] = test_config.get(
        "DATABASE_URI") if test_config else "sqlite:///shift_left.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

    # crear tablas si no existen
    with app.app_context():
        from . import models  # importa modelos para registrar metadata
        db.create_all()

    from .routes import bp
    app.register_blueprint(bp)

    return app
