from flask_wtf import FlaskForm
from wtforms import DateField, IntegerField, SelectField, SelectMultipleField, StringField
from wtforms.validators import DataRequired, Length
from wtforms.widgets import CheckboxInput, ListWidget

from .pricing import INGREDIENTE_LABELS, PRECIOS_INGREDIENTES, PRECIOS_TAMANO, TAMANO_LABELS


class MultiCheckboxField(SelectMultipleField):
    widget = ListWidget(prefix_label=False)
    option_widget = CheckboxInput()


class PedidoForm(FlaskForm):
    nombre = StringField("Nombre completo", validators=[DataRequired(), Length(max=120)])
    direccion = StringField("Direccion", validators=[DataRequired(), Length(max=200)])
    telefono = StringField("Telefono", validators=[DataRequired(), Length(max=20)])
    fecha_compra = DateField(
        "Fecha de compra", format="%Y-%m-%d", validators=[DataRequired()]
    )

    tamano = SelectField(
        "Tamano",
        choices=[],
    )
    ingredientes = MultiCheckboxField(
        "Ingredientes",
        choices=[],
    )
    numero_pizzas = IntegerField("Numero de pizzas")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.tamano.choices = [
            (key, f"{TAMANO_LABELS[key]} (${PRECIOS_TAMANO[key]:.2f})")
            for key in ("chica", "mediana", "grande")
        ]
        self.ingredientes.choices = [
            (key, f"{INGREDIENTE_LABELS[key]} (${PRECIOS_INGREDIENTES[key]:.2f})")
            for key in ("jamon", "champinones", "pina")
        ]


class ConsultaVentasForm(FlaskForm):
    tipo = SelectField(
        "Tipo de consulta",
        validators=[DataRequired()],
        choices=[("dia", "Por dia"), ("mes", "Por mes")],
    )
    valor = StringField("Dia o mes", validators=[DataRequired(), Length(max=20)])


class EmptyForm(FlaskForm):
    pass
