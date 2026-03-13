from flask import Blueprint

bp = Blueprint("pedidos", __name__)

from . import routes
