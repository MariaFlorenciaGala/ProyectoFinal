from flask import Blueprint, request, jsonify
from api.models.proyecto.proyecto import Proyecto
from api.utils.excepciones_modelos import IdInexistenteError
from api.utils.decoradores import token_requerido

proyectos_bp = Blueprint('proyectos', __name__)

@proyectos_bp.route('/proyectos', methods=['POST'])
def crear_proyecto():
    datos = request.get_json()
    
    if not datos:
        return jsonify({"error": "No se proporcionaron datos JSON"}), 400

    # Se valida la estructura del JSON contra el schema oficial
    es_valido, error = Proyecto.validar(datos)
    if not es_valido:
        return jsonify({"error": f"Error de validación: {error}"}), 400

    try:
        # Delegar la inserción a la base de datos al modelo
        nuevo_proyecto = Proyecto.post_proyecto(datos)
        return jsonify(nuevo_proyecto), 201
        
    except Exception as e:
        # se captura errores para evitar exposición
        return jsonify({"error": str(e)}), 500

@proyectos_bp.route('/proyectos', methods=['GET'])
def mostrar_proyectos_todos():
    try:
        proyectos = Proyecto.mostrar_todos()
        return jsonify(proyectos), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@proyectos_bp.route('/proyectos/<int:id>', methods=['GET'])
def mostrar_proyecto(id):
    try:
        proyecto = Proyecto.mostrar_por_id(id)
        return jsonify(proyecto), 200
    except IdInexistenteError as e:
        raise e  # deriva a manejadores.py (devuelve 404)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@proyectos_bp.route('/proyectos/<int:id>', methods=['DELETE'])
@token_requerido 
def eliminar_proyecto(id):
    try:
        Proyecto.eliminar(id)
        return jsonify({"mensaje": "Proyecto eliminado con éxito"}), 200
    except IdInexistenteError as e:
        raise e  # deriva a manejadores.py (devuelve 404)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@proyectos_bp.route('/proyectos/<int:id>', methods=['PUT'])
@token_requerido 
def actualizar_proyecto(id):
    datos = request.get_json()
    
    if not datos:
        return jsonify({"error": "No se proporcionaron datos JSON"}), 400

    # validación contra el schema
    es_valido, error = Proyecto.validar(datos)
    if not es_valido:
        return jsonify({"error": f"Error de validación: {error}"}), 400

    try:
        proyecto_actualizado = Proyecto.actualizar(id, datos)
        return jsonify(proyecto_actualizado), 200
        
    except IdInexistenteError as e:
        raise e  # deriva a manejadores.py (devuelve 404)
    except Exception as e:
        return jsonify({"error": str(e)}), 500