import unicodedata

from flask import flash, render_template
from sqlalchemy import extract, func
from sqlalchemy.orm import selectinload

from ..forms import ConsultaVentasForm
from ..models import Pedido
from . import bp

DIAS = {
    "lunes": 0,
    "martes": 1,
    "miercoles": 2,
    "jueves": 3,
    "viernes": 4,
    "sabado": 5,
    "domingo": 6,
}

MESES = {
    "enero": 1,
    "febrero": 2,
    "marzo": 3,
    "abril": 4,
    "mayo": 5,
    "junio": 6,
    "julio": 7,
    "agosto": 8,
    "septiembre": 9,
    "octubre": 10,
    "noviembre": 11,
    "diciembre": 12,
}


def normalize(text):
    return (
        unicodedata.normalize("NFKD", text.strip().lower())
        .encode("ascii", "ignore")
        .decode("ascii")
    )


@bp.route("/consulta", methods=["GET", "POST"])
def consulta():
    form = ConsultaVentasForm()
    base_query = (
        Pedido.query.options(
            selectinload(Pedido.cliente),
            selectinload(Pedido.detalles),
        )
        .order_by(Pedido.fecha.desc())
    )
    resultados = base_query.all()
    modo_consulta = "sin_filtros"
    descripcion_consulta = "Mostrando todas las ventas (sin filtros)."
    total_acumulado = round(sum(p.total for p in resultados), 2)

    if form.validate_on_submit():
        valor = normalize(form.valor.data)

        if form.tipo.data == "dia":
            dia_index = DIAS.get(valor)
            if dia_index is None:
                flash("Dia invalido. Ejemplo: lunes.", "warning")
            else:
                resultados = base_query.filter(func.weekday(Pedido.fecha) == dia_index).all()
                modo_consulta = "filtrado"
                descripcion_consulta = f"Filtro aplicado por dia: {form.valor.data.strip()}."
        else:
            mes_index = MESES.get(valor)
            if mes_index is None:
                flash("Mes invalido. Ejemplo: enero.", "warning")
            else:
                resultados = base_query.filter(extract("month", Pedido.fecha) == mes_index).all()
                modo_consulta = "filtrado"
                descripcion_consulta = f"Filtro aplicado por mes: {form.valor.data.strip()}."

        total_acumulado = round(sum(p.total for p in resultados), 2)

        if modo_consulta == "filtrado" and resultados:
            flash(f"Se encontraron {len(resultados)} ventas.", "success")
        elif modo_consulta == "filtrado":
            flash("No hay ventas para la consulta solicitada.", "info")

    elif form.is_submitted():
        flash("Revisa los datos de consulta.", "danger")

    return render_template(
        "ventas/consulta.html",
        form=form,
        resultados=resultados,
        total_acumulado=total_acumulado,
        modo_consulta=modo_consulta,
        descripcion_consulta=descripcion_consulta,
    )


@bp.route("/<int:pedido_id>")
def detalle(pedido_id):
    pedido = Pedido.query.options(
        selectinload(Pedido.cliente),
        selectinload(Pedido.detalles),
    ).get_or_404(pedido_id)
    return render_template("ventas/detalle.html", pedido=pedido)
