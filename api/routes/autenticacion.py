import os
import jwt
from datetime import datetime, timedelta, timezone
from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash

from api.db.db_config import get_db_connection
from api.models.usuario.usuario import Usuario
from api.utils.decoradores import validar_json
from jsonschema import ValidationError

# Creamos el Blueprint (se registra en __init__.py con url_prefix='/auth')
auth_bp = Blueprint('auth', __name__)


# ---------- Registro (Anto) ----------
@auth_bp.route('/registro', methods=['POST'])
def registrar_usuario():
    
    datos = request.get_json()
    
    if not datos:
        return jsonify({"error": "Faltan datos obligatorios"}), 400
    
    try:
        
        Usuario.crear_usuario(datos)
        return jsonify({"mensaje": "Usuario registrado con éxito"}), 201
    
    except ValidationError as e:
        return jsonify({"error": e.message}), 400
    except ValueError as e:
        return jsonify({"error": str(e)}), 409
    except Exception as e:
        return jsonify({"error": f"Error interno al registrar el usuario: {str(e)}"}), 500
    
       
# ---------- Login (Flor) ----------
@auth_bp.route('/login', methods=['POST'])          # URL final: /auth/login
@validar_json(Usuario.validar_login)
def login():
    datos = request.get_json()
    usuario = Usuario.verificar_credenciales(datos["email"], datos["password"])
    # El estándar de JWT dice que sub tiene que ser texto. Por eso token_requerido
    # hace int(payload["sub"]) al leerlo: es el camino inverso.
    token = jwt.encode(
        {"sub": str(usuario._id),
         "exp": datetime.now(timezone.utc) + timedelta(hours=2)},
        os.getenv("JWT_SECRET"),
        algorithm="HS256",
    )
    return jsonify({"token": token, "usuario": usuario.to_json()}), 200