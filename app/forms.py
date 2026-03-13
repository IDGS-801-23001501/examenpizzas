from flask_wtf import FlaskForm
from wtforms import DateField, IntegerField, SelectField, SelectMultipleField, StringField
from wtforms.validators import DataRequired, Length
from wtforms.widgets import CheckboxInput, ListWidget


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
        choices=[
            ("chica", "Chica"),
            ("mediana", "Mediana"),
            ("grande", "Grande"),
        ],
    )
    ingredientes = MultiCheckboxField(
        "Ingredientes",
        choices=[
            ("jamon", "Jamon"),
            ("champinones", "Champinones"),
            ("pina", "Pina"),
        ],
    )
    numero_pizzas = IntegerField("Numero de pizzas")


class ConsultaVentasForm(FlaskForm):
    tipo = SelectField(
        "Tipo de consulta",
        validators=[DataRequired()],
        choices=[("dia", "Por dia"), ("mes", "Por mes")],
    )
    valor = StringField("Dia o mes", validators=[DataRequired(), Length(max=20)])


class EmptyForm(FlaskForm):
    pass
