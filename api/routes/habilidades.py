from flask import Blueprint, request, jsonify, g
from api.models.habilidad.habilidad import Habilidad
from api.utils.decoradores import token_requerido, validar_json

habilidades_bp = Blueprint('habilidades', __name__)


@habilidades_bp.route('/habilidades', methods=['POST'])
@token_requerido
@validar_json(Habilidad.validar)
def agregar_habilidad():
    datos = request.get_json()
    nueva_habilidad = Habilidad.crear_habilidad(g.usuario_id, datos)
    return jsonify(nueva_habilidad), 201


@habilidades_bp.route('/habilidades', methods=['GET'])
@token_requerido
def obtener_habilidades():
    habilidades = Habilidad.mostrar_habilidades_por_usuario(g.usuario_id)
    return jsonify(habilidades), 200


@habilidades_bp.route('/habilidades', methods=['PUT'])
@token_requerido
@validar_json(Habilidad.validar)
def actualizar_habilidad():
    datos = request.get_json()
    resultado = Habilidad.actualizar_nivel(g.usuario_id, datos)
    return jsonify(resultado), 200


@habilidades_bp.route('/habilidades/<tipo>/<int:id_item>', methods=['DELETE'])
@token_requerido
def eliminar_habilidad(tipo, id_item):
    if tipo not in ['lenguaje', 'tecnologia']:
        return jsonify({"error": "El tipo en la URL debe ser 'lenguaje' o 'tecnologia'"}), 400
    Habilidad.eliminar(g.usuario_id, tipo, id_item)
    return '', 204