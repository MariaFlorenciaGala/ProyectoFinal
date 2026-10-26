from flask import Blueprint, jsonify

from api.models.usuario.usuario import Usuario

# ------------------ Flor ----------------

# Rutas públicas (sin token). 
publico_bp = Blueprint("publico", __name__)


@publico_bp.route("/portfolio",  methods=['GET'])
def listar_devs():    
    devs = Usuario.get_usuarios_publicos()
    return jsonify(devs), 200

# ---------------------------------------------------------
