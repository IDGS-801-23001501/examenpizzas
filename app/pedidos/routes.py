from datetime import date, datetime

from flask import flash, redirect, render_template, request, session, url_for

from ..extensions import db
from ..forms import EmptyForm, PedidoForm
from ..models import Cliente, DetallePedido, Pedido
from ..pricing import (
    INGREDIENTE_LABELS,
    PRECIOS_INGREDIENTES,
    PRECIOS_TAMANO,
    TAMANO_LABELS,
)
from . import bp


@bp.route("/")
def index():
    return redirect(url_for("pedidos.nuevo_pedido"))


@bp.route("/nuevo", methods=["GET", "POST"])
def nuevo_pedido():
    if "detalle_pedido" not in session:
        session["detalle_pedido"] = []
    if "pedido_encabezado" not in session:
        session["pedido_encabezado"] = None

    form = PedidoForm()
    empty_form = EmptyForm()
    detalle = session.get("detalle_pedido", [])
    encabezado = session.get("pedido_encabezado")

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

            if not encabezado:
                session["pedido_encabezado"] = {
                    "nombre": form.nombre.data.strip(),
                    "direccion": form.direccion.data.strip(),
                    "telefono": form.telefono.data.strip(),
                    "fecha_compra": form.fecha_compra.data.isoformat(),
                }

            detalle = session.get("detalle_pedido", [])
            tamano_precio = PRECIOS_TAMANO[form.tamano.data]
            ingredientes_precio = sum(
                PRECIOS_INGREDIENTES[ingrediente] for ingrediente in form.ingredientes.data
            )
            precio_unitario = tamano_precio + ingredientes_precio
            subtotal = precio_unitario * form.numero_pizzas.data

            detalle.append(
                {
                    "tamano": form.tamano.data,
                    "tamano_label": TAMANO_LABELS[form.tamano.data],
                    "tamano_precio": tamano_precio,
                    "ingredientes": form.ingredientes.data,
                    "ingredientes_label": ", ".join(
                        INGREDIENTE_LABELS[item] for item in form.ingredientes.data
                    ),
                    "ingredientes_precio": ingredientes_precio,
                    "numero_pizzas": form.numero_pizzas.data,
                    "precio_unitario": precio_unitario,
                    "subtotal": subtotal,
                }
            )
            session["detalle_pedido"] = detalle
            session.modified = True
            flash("Pizza agregada al detalle.", "success")
            return redirect(url_for("pedidos.nuevo_pedido"))

        if action == "finish":
            if not encabezado and not form.validate_on_submit():
                flash("Revisa los datos del cliente y la fecha.", "danger")
                return redirect(url_for("pedidos.nuevo_pedido"))

            detalle = session.get("detalle_pedido", [])
            if not detalle:
                flash("Debes agregar al menos una pizza antes de terminar.", "warning")
                return redirect(url_for("pedidos.nuevo_pedido"))

            total = round(sum(item["subtotal"] for item in detalle), 2)
            if encabezado:
                fecha_base = date.fromisoformat(encabezado["fecha_compra"])
                nombre = encabezado["nombre"]
                direccion = encabezado["direccion"]
                telefono = encabezado["telefono"]
            else:
                fecha_base = form.fecha_compra.data
                nombre = form.nombre.data.strip()
                direccion = form.direccion.data.strip()
                telefono = form.telefono.data.strip()

            fecha_pedido = datetime.combine(fecha_base, datetime.min.time())

            cliente = Cliente(
                nombre=nombre,
                direccion=direccion,
                telefono=telefono,
            )
            pedido = Pedido(cliente=cliente, fecha=fecha_pedido, total=total)

            for item in detalle:
                pedido.detalles.append(
                    DetallePedido(
                        tamano=item["tamano"],
                        ingredientes=", ".join(
                            INGREDIENTE_LABELS[ingrediente] for ingrediente in item["ingredientes"]
                        ),
                        numero_pizzas=item["numero_pizzas"],
                        subtotal=item["subtotal"],
                    )
                )

            db.session.add(pedido)
            db.session.commit()

            session["detalle_pedido"] = []
            session["pedido_encabezado"] = None
            session.modified = True
            flash(f"Pedido registrado correctamente. Total a pagar: ${total:.2f}", "success")
            return redirect(url_for("pedidos.nuevo_pedido"))

    if request.method == "GET" and encabezado:
        form.nombre.data = encabezado["nombre"]
        form.direccion.data = encabezado["direccion"]
        form.telefono.data = encabezado["telefono"]
        form.fecha_compra.data = date.fromisoformat(encabezado["fecha_compra"])

    encabezado_bloqueado = bool(encabezado and len(detalle) > 0)
    total_actual = round(sum(item["subtotal"] for item in detalle), 2)
    return render_template(
        "pedidos/nuevo.html",
        form=form,
        empty_form=empty_form,
        detalle=detalle,
        total_actual=total_actual,
        encabezado=encabezado,
        encabezado_bloqueado=encabezado_bloqueado,
        precios_tamano=PRECIOS_TAMANO,
        tamano_labels=TAMANO_LABELS,
        precios_ingredientes=PRECIOS_INGREDIENTES,
        ingrediente_labels=INGREDIENTE_LABELS,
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


@bp.route("/limpiar-captura", methods=["POST"])
def limpiar_captura():
    form = EmptyForm()
    if not form.validate_on_submit():
        flash("Solicitud invalida.", "danger")
        return redirect(url_for("pedidos.nuevo_pedido"))

    flash("Formulario de pizza limpiado.", "info")
    return redirect(url_for("pedidos.nuevo_pedido"))


@bp.route("/cancelar", methods=["POST"])
def cancelar_venta():
    form = EmptyForm()
    if not form.validate_on_submit():
        flash("Solicitud invalida.", "danger")
        return redirect(url_for("pedidos.nuevo_pedido"))

    session["detalle_pedido"] = []
    session["pedido_encabezado"] = None
    session.modified = True
    flash("Venta cancelada. Puedes iniciar un pedido nuevo.", "warning")
    return redirect(url_for("pedidos.nuevo_pedido"))
