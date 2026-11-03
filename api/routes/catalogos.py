from flask import Blueprint, jsonify, request
import requests
from api.db.db_config import get_db_connection

catalogos_bp = Blueprint('catalogos', __name__)

@catalogos_bp.route('/lenguajes', methods=['GET', 'POST', 'PUT', 'DELETE'])
def gestionar_lenguajes():
    # Rechazar cualquier método que no sea GET con 405
    if request.method != 'GET':
        return jsonify({"error": "Método no permitido. El catálogo de lenguajes es de solo lectura."}), 405
        
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # búsqueda parcial
    # esta variable guarda lo que viene después de GET /lenguajes?nombre=
    nombre_filtro = request.args.get('nombre')

    # si se hizo una búsqueda parcial, se devulve lo que coincida con esa búsqueda 
    if nombre_filtro:
            cursor.execute(
                "SELECT id, nombre FROM lenguajes WHERE nombre LIKE %s", 
                (f"%{nombre_filtro}%",)
            )
    # si no hubo búsqueda parcial, se devuelve todo
    else:
        cursor.execute("SELECT id, nombre FROM lenguajes")

    datos = cursor.fetchall()
    
    cursor.close()
    connection.close()
    
    return jsonify(datos), 200

@catalogos_bp.route('/tecnologias', methods=['GET', 'POST', 'PUT', 'DELETE'])
def gestionar_tecnologias():
    # Rechazar cualquier método que no sea GET con 405
    if request.method != 'GET':
        return jsonify({"error": "Método no permitido. El catálogo de tecnologías es de solo lectura."}), 405
        
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)
    
    # búsqueda parcial
    # esta variable guarda lo que viene después de GET /tecnologias?nombre=
    nombre_filtro = request.args.get('nombre')

    # si se hizo una búsqueda parcial, se devuelve lo que coincida con esa búsqueda 
    if nombre_filtro:
        cursor.execute(
            "SELECT id, nombre, categoria FROM tecnologias WHERE nombre LIKE %s", 
            (f"%{nombre_filtro}%",)
        )
    # si no hubo búsqueda parcial, se devuelve todo
    else:
        cursor.execute("SELECT id, nombre, categoria FROM tecnologias")
        
    datos = cursor.fetchall()
    
    cursor.close()
    connection.close()
    
    return jsonify(datos), 200


# Puente temporal hacia la API del profe (hasta 05/11)
@catalogos_bp.route('/catalogo/<tipo>', methods=['GET'])
def puente_catalogo(tipo):
    if tipo not in ['lenguajes', 'tecnologias']:
        return jsonify({"error": "Catálogo no encontrado"}), 404

    url_externa = f"https://carlosdevuni.pythonanywhere.com/api/v0/{tipo}"
    
    try:
        respuesta = requests.get(url_externa, timeout=10)
        return jsonify(respuesta.json()), respuesta.status_code
    except requests.exceptions.RequestException:
        return jsonify({"error": "El servidor del profesor no responde"}), 500