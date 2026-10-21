import os
import jwt
from datetime import datetime, timedelta, timezone
from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash

from api.db.db_config import get_db_connection
from api.models.usuario.usuario import Usuario
from api.utils.decoradores import validar_json

# Creamos el Blueprint (se registra en __init__.py con url_prefix='/auth')
auth_bp = Blueprint('auth', __name__)


# ---------- Registro (Anto) ----------
@auth_bp.route('/registro', methods=['POST'])
def registrar_usuario():
    
    datos = request.get_json()
    
    # Validación TEMPORAL (hasta que conectemos el jsonschema)
    # Esta validación manual con el INSERT directo con SQL se van a reemplazar 
    # cuando el modelo 'Usuario' esté terminado. 
    # La idea es que la ruta solo llame a Usuario.post_usuarios(datos) 
    # y que la validación se haga heredando de ModeloBase con jsonschema, después la actualizamos
    if not datos or 'nombre' not in datos or 'email' not in datos or 'password' not in datos:
        return jsonify({"error": "Faltan datos obligatorios"}), 400

    nombre = datos['nombre']
    email = datos['email']
    
    # 2. Hasheamos la contraseña ANTES de tocar la base
    password_hasheada = generate_password_hash(datos['password'])

    # 3. Abrimos conexión y cursor al estilo de la cátedra
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # 4. Verificamos que el email no esté repetido
        cursor.execute("SELECT id FROM usuarios WHERE email = %s", (email,))
        if cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({"error": "El email ya está registrado"}), 409

        # 5. Insertamos el usuario nuevo con la contraseña encriptada
        cursor.execute(
            "INSERT INTO usuarios (nombre, email, password) VALUES (%s, %s, %s)",
            (nombre, email, password_hasheada)
        )
        conn.commit() # ¡Clave para guardar los datos!

        # Cerramos explícitamente por el camino del éxito
        cursor.close()
        conn.close()

        return jsonify({"mensaje": "Usuario registrado con éxito"}), 201

    except Exception as e:
        # Si algo explota, también cerramos explícitamente antes de devolver el error
        cursor.close()
        conn.close()
        return jsonify({"error": "Error interno al registrar el usuario"}), 500


# ---------- Login (Flor) ----------
@auth_bp.route('/login', methods=['POST'])          # URL final: /auth/login
@validar_json(Usuario.validar_login)
def login(datos):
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