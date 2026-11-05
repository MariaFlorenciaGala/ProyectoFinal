from api.services import servicio_token
from flask import Blueprint, jsonify

from api.models.usuario.usuario import Usuario
from api.utils.decoradores import validar_json, requiere_autenticacion

# Creamos el Blueprint (se registra en __init__.py con url_prefix='/auth')
auth_bp = Blueprint('auth', __name__)


# ---------- Registro (Anto) ----------
@auth_bp.route('/registro', methods=['POST'])
# agrego el validador de Flor
@validar_json(Usuario.validar)
def registrar_usuario(datos):
    # los datos ya fueron validados por el decorador
    # así que no hace falta validar de nuevo    
    Usuario.registrar(datos)
    return jsonify({"mensaje": "Usuario registrado con éxito"}), 201
    
       
# ---------- Login (Flor) ----------
@auth_bp.route('/login', methods=['POST'])          # URL final: /auth/login
@validar_json(Usuario.validar_login)
def login(datos):
    usuario = Usuario.verificar_credenciales(datos["email"], datos["password"])
    token, expira_en = servicio_token.generar_token(usuario._id)
    return jsonify({
        "token": token,
        "tipoToken": "Bearer",
        "expiraEn": expira_en,
        "usuario": usuario.to_json(),
    }), 200
    
# ---------- Cambio de contraseña (Flor) ----------
@auth_bp.route('/password', methods=['PUT'])        # URL final: /auth/password
@requiere_autenticacion()
@validar_json(Usuario.validar_cambio_password)
def cambiar_password(datos, identidad):
    Usuario.cambiar_password(identidad["id"], datos["password_actual"], datos["password_nueva"])
    return jsonify({"message": "Contraseña actualizada"}), 200