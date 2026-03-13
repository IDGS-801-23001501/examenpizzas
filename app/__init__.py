from flask import Flask, redirect, url_for

from config import Config
from .extensions import csrf, db, migrate


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    csrf.init_app(app)

    from . import models
    from .pedidos import bp as pedidos_bp
    from .ventas import bp as ventas_bp

    app.register_blueprint(pedidos_bp, url_prefix="/pedidos")
    app.register_blueprint(ventas_bp, url_prefix="/ventas")

    @app.route("/")
    def home():
        return redirect(url_for("pedidos.nuevo_pedido"))

    return app
