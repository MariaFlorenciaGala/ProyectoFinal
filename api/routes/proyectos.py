from flask import Blueprint, request, jsonify
from api.models.proyecto.proyecto import Proyecto
from api.utils.excepciones_modelos import IdInexistenteError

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