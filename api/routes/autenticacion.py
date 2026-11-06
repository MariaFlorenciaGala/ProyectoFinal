from api.services import servicio_token, auth_service
from flask import Blueprint, jsonify, request

from api.models.usuario.usuario import Usuario
from api.utils.decoradores import validar_json, requiere_autenticacion

# Creamos el Blueprint (se registra en __init__.py con url_prefix='/auth')
auth_bp = Blueprint('auth', __name__)


# ---------- Registro ----------
@auth_bp.route('/registro', methods=['POST'])
# agrego el validador de Flor
@validar_json(Usuario.validar)
def registrar_usuario(datos):
    # los datos ya fueron validados por el decorador
    # así que no hace falta validar de nuevo    
    Usuario.registrar(datos)
    return jsonify({"mensaje": "Usuario registrado con éxito"}), 201
    
       
# ---------- Login ----------
@auth_bp.route('/login', methods=['POST'])          # URL final: /auth/login
def login(datos):
    auth = request.authorization
    if not auth or not auth.username or not auth.password:
        return jsonify({"error": "Faltan credenciales (Basic Auth)"}), 401
    
    # La ruta ahora llama al servicio "auth_service" para iniciar la sesión
    respuesta = auth_service.iniciar_sesion(datos["email"], datos["password"])
    return jsonify(respuesta), 200
    
# ---------- Cambio de contraseña ----------
@auth_bp.route('/password', methods=['PUT'])        # URL final: /auth/password
@requiere_autenticacion()
@validar_json(Usuario.validar_cambio_password)
def cambiar_password(datos, identidad):
    #y ahora acá también utilizamos auth_service
    auth_service.cambiar_password(identidad["id"], datos["password_actual"], datos["password_nueva"])
    return jsonify({"message": "Contraseña actualizada"}), 200