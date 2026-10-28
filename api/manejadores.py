from flask import jsonify
from api import app
from api.utils.excepciones_modelos import (
    IdInexistenteError, 
    ColumnaUnicaDuplicadaError, 
    PermisoDenegadoError,
    ColumnaNoNulaError
)
from api.utils.excepciones_request import RequestError, AutenticacionError

# Descomentar cuando esté implementado
# from api.utils.excepciones_servicios import APIProfesorError

@app.errorhandler(IdInexistenteError)
def manejar_id_inexistente(error):
    return jsonify({"error": str(error)}), 404

@app.errorhandler(ColumnaUnicaDuplicadaError)
def manejar_columna_duplicada(error):
    return jsonify({"error": str(error)}), 400

@app.errorhandler(ColumnaNoNulaError)
def manejar_columna_no_nula(error):
    return jsonify({"error": str(error)}), 400

@app.errorhandler(PermisoDenegadoError)
def manejar_permiso_denegado(error):
    return jsonify({"error": str(error)}), 403

# @app.errorhandler(APIProfesorError)
# def manejar_api_profesor_error(error):
#     return jsonify({"error": "El catálogo externo no está disponible. Intente más tarde."}), 503

# Agrego errores de autenticación  

# token ausente/vencido/inválido y credenciales malas
@app.errorhandler(AutenticacionError)      
def manejar_autenticacion(error):
    return jsonify({"error": str(error)}), 401

# JSON inválido o que no cumple el schema
@app.errorhandler(RequestError)            
def manejar_request(error):
    return jsonify({"error": str(error)}), 400
