from flask import Blueprint
auth_bp = Blueprint("auth", __name__, template_folder="../../templates")
from . import routes  # <-- importante para registrar las vistas
