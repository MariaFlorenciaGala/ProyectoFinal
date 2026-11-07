from flask import Blueprint, request, jsonify
from api.db.db_config import get_db_connection
from api.models.usuario.usuario import Usuario
from api.utils.decoradores import requiere_autenticacion
from api.utils.excepciones_auth import AccesoDenegadoError

usuarios_bp = Blueprint('usuarios', __name__)


@usuarios_bp.get('/usuarios/<int:id>')
@requiere_autenticacion()                  # requiere_autenticacion controla que el id de la URL sea el del token 
def obtener_usuario(id, identidad):
    usuario = Usuario.buscar_por_id(id)
    return jsonify(usuario.to_json()), 200



@usuarios_bp.put('/usuarios/<int:id>')
@requiere_autenticacion()
def editar_usuario(id, identidad):
    datos = request.get_json()
    if not datos:
        return jsonify({"error": "No se enviaron datos"}), 400

    usuario = Usuario.actualizar(id, datos)
    return jsonify(usuario.to_json()), 200



@usuarios_bp.delete('/usuarios/<int:id>')
@requiere_autenticacion()
def eliminar_usuario(id, identidad):
    Usuario.eliminar_usuario(id)
    return jsonify({"mensaje": "Usuario eliminado exitosamente"}), 200