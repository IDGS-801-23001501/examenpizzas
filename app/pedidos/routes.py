from datetime import datetime

from flask import flash, redirect, render_template, request, session, url_for

from ..extensions import db
from ..forms import EmptyForm, PedidoForm
from ..models import Cliente, DetallePedido, Pedido
from . import bp

PRECIOS = {"chica": 40.0, "mediana": 80.0, "grande": 120.0}


@bp.route("/")
def index():
    return redirect(url_for("pedidos.nuevo_pedido"))


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo_pedido():
    if "detalle_pedido" not in session:
        session["detalle_pedido"] = []

    form = PedidoForm()
    empty_form = EmptyForm()

    if request.method == "POST":
        action = request.form.get("action")
        if action == "add":
            if not form.validate_on_submit():
                flash("Revisa los datos del formulario.", "danger")
                return redirect(url_for("pedidos.nuevo_pedido"))

            if not form.ingredientes.data or not form.numero_pizzas.data:
                flash("Para agregar, selecciona ingredientes y cantidad valida.", "warning")
                return redirect(url_for("pedidos.nuevo_pedido"))

            if form.numero_pizzas.data <= 0:
                flash("La cantidad de pizzas debe ser mayor a 0.", "warning")
                return redirect(url_for("pedidos.nuevo_pedido"))

            detalle = session.get("detalle_pedido", [])
            subtotal = PRECIOS[form.tamano.data] * form.numero_pizzas.data

            detalle.append(
                {
                    "tamano": form.tamano.data,
                    "tamano_label": dict(form.tamano.choices)[form.tamano.data],
                    "ingredientes": form.ingredientes.data,
                    "ingredientes_label": ", ".join(form.ingredientes.data),
                    "numero_pizzas": form.numero_pizzas.data,
                    "subtotal": subtotal,
                }
            )
            session["detalle_pedido"] = detalle
            session.modified = True
            flash("Pizza agregada al detalle.", "success")
            return redirect(url_for("pedidos.nuevo_pedido"))

        if action == "finish":
            if not form.validate_on_submit():
                flash("Revisa los datos del cliente y la fecha.", "danger")
                return redirect(url_for("pedidos.nuevo_pedido"))

            detalle = session.get("detalle_pedido", [])
            if not detalle:
                flash("Debes agregar al menos una pizza antes de terminar.", "warning")
                return redirect(url_for("pedidos.nuevo_pedido"))

            total = round(sum(item["subtotal"] for item in detalle), 2)
            fecha_pedido = datetime.combine(form.fecha_compra.data, datetime.min.time())

            cliente = Cliente(
                nombre=form.nombre.data.strip(),
                direccion=form.direccion.data.strip(),
                telefono=form.telefono.data.strip(),
            )
            pedido = Pedido(cliente=cliente, fecha=fecha_pedido, total=total)

            for item in detalle:
                pedido.detalles.append(
                    DetallePedido(
                        tamano=item["tamano"],
                        ingredientes=", ".join(item["ingredientes"]),
                        numero_pizzas=item["numero_pizzas"],
                        subtotal=item["subtotal"],
                    )
                )

            db.session.add(pedido)
            db.session.commit()

            session["detalle_pedido"] = []
            session.modified = True
            flash(f"Pedido registrado correctamente. Total a pagar: ${total:.2f}", "success")
            return redirect(url_for("pedidos.nuevo_pedido"))

    detalle = session.get("detalle_pedido", [])
    total_actual = round(sum(item["subtotal"] for item in detalle), 2)
    return render_template(
        "pedidos/nuevo.html",
        form=form,
        empty_form=empty_form,
        detalle=detalle,
        total_actual=total_actual,
    )


@bp.route("/quitar/<int:index>", methods=["POST"])
def quitar_item(index):
    form = EmptyForm()
    if not form.validate_on_submit():
        flash("Solicitud invalida.", "danger")
        return redirect(url_for("pedidos.nuevo_pedido"))

    detalle = session.get("detalle_pedido", [])
    if 0 <= index < len(detalle):
        detalle.pop(index)
        session["detalle_pedido"] = detalle
        session.modified = True
        flash("Pizza eliminada del detalle.", "info")
    else:
        flash("No se encontro el elemento a eliminar.", "warning")

    return redirect(url_for("pedidos.nuevo_pedido"))
