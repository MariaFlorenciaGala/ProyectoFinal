from flask import Blueprint, jsonify

from api.models.usuario.usuario import Usuario
from api.models.habilidad.habilidad import Habilidad

# ------------------ Flor ----------------

# Rutas públicas (sin token). 
publico_bp = Blueprint("publico", __name__)


@publico_bp.route("/portfolio",  methods=['GET'])
def listar_devs():    
    devs = Usuario.get_usuarios_publicos()
    return jsonify(devs), 200

# ---------------------------------------------------------

# ------------------ Anto ----------------

def obtener_habilidades(cur, usuario_id):

    return Habilidad.obtener_por_usuario(cur, usuario_id)

