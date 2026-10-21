from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash
from api.db.db_config import get_db_connection

# Creamos el Blueprint
auth_bp = Blueprint('auth', __name__)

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