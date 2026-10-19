from api.utils.excepciones_servicios import APIProfesorError

# Adentro de registrar_manejadores(app)
#    @app.errorhandler(APIProfesorError)
#    def manejar_api_profesor_error(error):
#        return jsonify({"message": "El catálogo externo no está disponible. Intente más tarde."}), 503