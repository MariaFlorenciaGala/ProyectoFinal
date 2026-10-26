from flask import Blueprint, request, jsonify, g
from api.db.db_config import get_db_connection
from api.utils.decoradores import token_requerido

usuarios_bp = Blueprint('usuarios', __name__)

@usuarios_bp.put('/usuarios/<int:id>')
@token_requerido
def editar_usuario(id):
    #validar que el id de la url coincida con el id del token
    if id != g.usuario_id:
        # el token es válido pero no pertenece al usuario
        return jsonify({"error": "Solo podés acceder y editar tu propio perfil"}), 403
        
    datos = request.get_json()
    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    nombre = datos.get("nombre")
    bio = datos.get("bio")
    
    if not nombre and not bio:
        return jsonify({"error": "Faltan campos para actualizar"}), 400

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # intentamos pasar los cambios
    try:
        campos = []
        valores = []
        
        if nombre:
            campos.append("nombre = %s")
            valores.append(nombre)
        if bio:
            campos.append("bio = %s")
            valores.append(bio)
            
        valores.append(id)
        
        query = f"UPDATE usuarios SET {', '.join(campos)} WHERE id = %s"
        cursor.execute(query, valores)
        connection.commit()
        
        # devuelve los datos actualizados
        cursor.execute("SELECT id, nombre, bio FROM usuarios WHERE id = %s", (id,))
        usuario_actualizado = cursor.fetchone()
        
        return jsonify(usuario_actualizado), 200
        
    except Exception as e:
        connection.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        cursor.close()
        connection.close()