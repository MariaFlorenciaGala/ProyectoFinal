from flask import Blueprint, request, jsonify, g
from api.models.habilidad.habilidad import HABILIDAD_SCHEMA, Habilidad
from api.utils.decoradores import token_requerido, validar_json
import jsonschema

habilidades_bp = Blueprint('habilidades', __name__)

# Esta función es el puente entre JSON Schema y el decorador q armamos para validar, 
# ya que el decorador espera una función que devuelva True o False y un mensaje de error.
def validador_habilidad(datos):
    try:
        jsonschema.validate(instance=datos, schema=HABILIDAD_SCHEMA)
        return True, None
    except jsonschema.ValidationError as e:
        # Si falla, devuelve False y el mensaje exacto de qué falló
        return False, e.message


@habilidades_bp.route('/habilidades', methods=['POST'])
@token_requerido
@validar_json(validador_habilidad)
def agregar_habilidad():
    datos = request.get_json(silent=True)
    
    if not datos:
        return jsonify({"error": "El cuerpo de la petición debe ser un JSON válido"}), 400

    try:
        nueva_habilidad = Habilidad.crear_habilidad(g.usuario_id, datos)
        return jsonify(nueva_habilidad), 201
    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500


@habilidades_bp.route('/habilidades', methods=['GET'])
@token_requerido
def obtener_habilidades():
    try:
        habilidades = Habilidad.mostrar_habilidades_por_usuario(g.usuario_id)
        return jsonify(habilidades), 200
    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500


@habilidades_bp.route('/habilidades', methods=['PUT'])
@token_requerido
@validar_json(validador_habilidad)
def actualizar_habilidad():
    datos = request.get_json(silent=True)
    if not datos:
        return jsonify({"error": "Faltan los datos JSON"}), 400

    try:
        resultado = Habilidad.actualizar_nivel(g.usuario_id, datos)
        return jsonify(resultado), 200
    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500


@habilidades_bp.route('/habilidades/<tipo>/<int:id_item>', methods=['DELETE'])
@token_requerido
def eliminar_habilidad(tipo, id_item):
    if tipo not in ['lenguaje', 'tecnologia']:
        return jsonify({"error": "El tipo en la URL debe ser 'lenguaje' o 'tecnologia'"}), 400
        
    try:
        Habilidad.eliminar(g.usuario_id, tipo, id_item)
        return '', 204
    except Exception as e:
        return jsonify({"error": "Error interno del servidor", "detalle": str(e)}), 500