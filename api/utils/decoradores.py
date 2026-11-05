from functools import wraps
from flask import request
from api.services import servicio_token
from api.utils.excepciones_request import CuerpoInvalidoError, DatosNoValidosError
from api.utils.excepciones_auth import TokenInvalidoError, AccesoDenegadoError

def validar_json(modelo_validar):
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            datos = request.get_json(silent=True)

            if datos is None:
                raise CuerpoInvalidoError()

            es_valido, error = modelo_validar(datos)
            if not es_valido:
                raise DatosNoValidosError(error)

            return func(*args, datos=datos, **kwargs)
        return wrapper
    return decorador

#Agrego la decoración para verificar el token de autenticación como la aplica el profe
def requiere_autenticacion():
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            esquema, _, token = request.headers.get("Authorization", "").partition(" ")
            if esquema.lower() != "bearer" or not token:
                raise TokenInvalidoError("Falta el token de autenticación")

            identidad = servicio_token.verificar_token(token.strip())

            # Verificar si la identidad coincide con el id de la ruta
            if "id" in kwargs and identidad["id"] != kwargs["id"]:
                raise AccesoDenegadoError()

            return func(*args, identidad=identidad, **kwargs)
        return wrapper
    return decorador

# Lee identidad (la deja requiere_autenticacion) y el id del recurso por su nombre
def verificar_propietario(modelo, nombre_id):
    """ Función para verificar si el usuario es propietario de lo que quiere modificar
    Toma como parámetro el modelo que se quiere modificar (Proyecto)
    Si el id del usuario no coincide con el propietario, lo rechaza con un 403
    Si es el propietario, sigue el funcionamiento normal
    """
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            recurso = modelo.mostrar_por_id(kwargs[nombre_id])
            if recurso["id_usuario"] != kwargs["identidad"]["id"]:
                raise AccesoDenegadoError()
            return func(*args, **kwargs)
        return wrapper
    return decorador