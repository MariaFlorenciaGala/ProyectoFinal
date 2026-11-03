from flask import Blueprint, request, jsonify, g
from api.models.proyecto.proyecto import Proyecto
from api.utils.excepciones_modelos import IdInexistenteError, PermisoDenegadoError
from api.utils.excepciones_request import DatosNoValidosError
from api.utils.decoradores import token_requerido, validar_json, verificar_propietario

proyectos_bp = Blueprint('proyectos', __name__)

@proyectos_bp.route('/proyectos', methods=['POST'])
@token_requerido
@validar_json(Proyecto.validar)
def crear_proyecto():
    datos = request.get_json()
    
    # Inyectamos el usuario que está creando el proyecto de forma segura
    datos["id_usuario"] = g.usuario_id 

    try:
        nuevo_proyecto = Proyecto.post_proyecto(datos)
        return jsonify(nuevo_proyecto), 201
    except DatosNoValidosError:          
        raise  #el raise solo lo deriva a manejadores.py (devuelve 400)
    except Exception as e:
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
@verificar_propietario(Proyecto)
def eliminar_proyecto(id):
    try:
        Proyecto.eliminar(id)
        return jsonify({"mensaje": "Proyecto eliminado con éxito"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@proyectos_bp.route('/proyectos/<int:id>', methods=['PUT'])
@token_requerido 
@verificar_propietario(Proyecto)
@validar_json(Proyecto.validar)
def actualizar_proyecto(id):
    datos = request.get_json()
    try:
        proyecto_actualizado = Proyecto.actualizar(id, datos)
        return jsonify(proyecto_actualizado), 200
    except DatosNoValidosError:          
        raise  #el raise solo lo deriva a manejadores.py (devuelve 400)
    except Exception as e:
        return jsonify({"error": str(e)}), 500