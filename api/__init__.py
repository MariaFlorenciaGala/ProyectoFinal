import logging
from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

# 1. Leer el archivo .env
load_dotenv()

# 2. Configurar el log
logging.basicConfig(filename="api.log", level=logging.INFO)

# 3. Crear la instancia de Flask
app = Flask(__name__)
app.json.ensure_ascii = False

# 4. Activar CORS para que el frontend pueda llamar a la API
CORS(app)

# 5. Hacer que los errores 404 y 500 respondan en JSON
@app.errorhandler(404)
def no_encontrado(e):
    return jsonify({"error": "Recurso no encontrado"}), 404

@app.errorhandler(500)
def error_interno(e):
    return jsonify({"error": "Error interno del servidor"}), 500

# Ruta de prueba original
@app.route('/', methods=["GET"])
def test():
    return jsonify({"mensaje": "Api en funcionamiento"}), 200

# ==========================================
# IMPORTACIÓN Y REGISTRO DE BLUEPRINTS
# ==========================================
# Importamos las rutas asumiendo los nombres de los blueprints por convención
# (VA A FALLAR HASTA ARMAR LOS ARCHIVOS CON LOS BLUEPRINTS EN /routes)
##from api.routes.autenticacion import auth_bp
##from api.routes.catalogos import catalogos_bp
##from api.routes.habilidades import habilidades_bp
##from api.routes.proyectos import proyectos_bp
##from api.routes.publico import publico_bp

# Registramos los blueprints en la app
##app.register_blueprint(auth_bp)
##app.register_blueprint(catalogos_bp)
##app.register_blueprint(habilidades_bp)
##app.register_blueprint(proyectos_bp)
##app.register_blueprint(publico_bp)

# ==========================================
# MANEJADORES DE ERRORES GLOBALES
# ==========================================
# Importamos el archivo de manejadores para que Flask atrape las excepciones 
# personalizadas (como IdInexistenteError) y devuelva el JSON correcto.
import api.manejadores