from datetime import datetime

from .extensions import db


class Cliente(db.Model):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    direccion = db.Column(db.String(200), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)

    pedidos = db.relationship("Pedido", backref="cliente", lazy=True)


class Pedido(db.Model):
    __tablename__ = "pedidos"

    id = db.Column(db.Integer, primary_key=True)

    cliente_id = db.Column(db.Integer, db.ForeignKey("clientes.id"), nullable=False)

    fecha = db.Column(db.DateTime, default=datetime.utcnow)

    total = db.Column(db.Float, nullable=False)

    detalles = db.relationship(
        "DetallePedido", backref="pedido", cascade="all, delete-orphan", lazy=True
    )


class DetallePedido(db.Model):
    __tablename__ = "detalle_pedido"

    id = db.Column(db.Integer, primary_key=True)

    pedido_id = db.Column(db.Integer, db.ForeignKey("pedidos.id"), nullable=False)

    tamano = db.Column(db.String(20), nullable=False)
    ingredientes = db.Column(db.String(200), nullable=False)

    numero_pizzas = db.Column(db.Integer, nullable=False)

    subtotal = db.Column(db.Float, nullable=False)
