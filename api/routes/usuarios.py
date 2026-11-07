from flask import Blueprint, request, jsonify
from api.db.db_config import get_db_connection
from api.models.usuario.usuario import Usuario
from api.utils.decoradores import requiere_autenticacion

usuarios_bp = Blueprint('usuarios', __name__)

@usuarios_bp.put('/usuarios/<int:id>')
@requiere_autenticacion()
def editar_usuario(id, identidad):
    # requiere_autenticacion ya controla que el id de la URL sea el del token (si no, 403)
        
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
  