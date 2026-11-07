from flask import Blueprint, jsonify
from api.models.proyecto.proyecto import Proyecto
from api.utils.decoradores import requiere_autenticacion, validar_json, verificar_propietario

proyectos_bp = Blueprint('proyectos', __name__)

@proyectos_bp.route('/proyectos', methods=['POST'])
@requiere_autenticacion()
@validar_json(Proyecto.validar)
def crear_proyecto(datos, identidad):
    # Inyectamos el usuario que está creando el proyecto de forma segura
    datos["id_usuario"] = identidad["id"]
    nuevo_proyecto = Proyecto.post_proyecto(datos)
    return jsonify(nuevo_proyecto), 201


@proyectos_bp.route('/proyectos', methods=['GET'])
def mostrar_proyectos_todos():
    proyectos = Proyecto.mostrar_todos()
    return jsonify(proyectos), 200


@proyectos_bp.route('/proyectos/<int:id_proyecto>', methods=['GET'])
def mostrar_proyecto(id_proyecto):
    proyecto = Proyecto.mostrar_por_id(id_proyecto)
    return jsonify(proyecto), 200

@proyectos_bp.route('/proyectos/<int:id_proyecto>', methods=['DELETE'])
@requiere_autenticacion()
@verificar_propietario(Proyecto, "id_proyecto")
def eliminar_proyecto(id_proyecto, identidad):
    Proyecto.eliminar(id_proyecto)
    return jsonify({"mensaje": "Proyecto eliminado con éxito"}), 200

@proyectos_bp.route('/proyectos/<int:id_proyecto>', methods=['PUT'])
@requiere_autenticacion()
@verificar_propietario(Proyecto, "id_proyecto")
@validar_json(Proyecto.validar)
def actualizar_proyecto(id_proyecto, datos, identidad): 
    proyecto_actualizado = Proyecto.actualizar(id_proyecto, datos)
    return jsonify(proyecto_actualizado), 200