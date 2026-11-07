from flask import Blueprint, jsonify
from api.models.habilidad.habilidad import Habilidad
from api.utils.decoradores import requiere_autenticacion, validar_json
from api.utils.excepciones_request import DatosNoValidosError

habilidades_bp = Blueprint('habilidades', __name__)


@habilidades_bp.route('/habilidades', methods=['POST'])
@requiere_autenticacion()
@validar_json(Habilidad.validar)
def agregar_habilidad(datos, identidad):
    nueva_habilidad = Habilidad.crear_habilidad(identidad["id"], datos)
    return jsonify(nueva_habilidad), 201


@habilidades_bp.route('/habilidades', methods=['GET'])
@requiere_autenticacion()
def obtener_habilidades(identidad):
    habilidades = Habilidad.mostrar_habilidades_por_usuario(identidad["id"])
    return jsonify(habilidades), 200


@habilidades_bp.route('/habilidades', methods=['PUT'])
@requiere_autenticacion()
@validar_json(Habilidad.validar)
def actualizar_habilidad(datos, identidad):
    resultado = Habilidad.actualizar_nivel(identidad["id"], datos)
    return jsonify(resultado), 200


@habilidades_bp.route('/habilidades/<tipo>/<int:id_item>', methods=['DELETE'])
@requiere_autenticacion()
def eliminar_habilidad(tipo, id_item, identidad):
    if tipo not in ['lenguaje', 'tecnologia']:
        raise DatosNoValidosError("El tipo en la URL debe ser 'lenguaje' o 'tecnologia'")
    Habilidad.eliminar(identidad["id"], tipo, id_item)    
    return '', 204