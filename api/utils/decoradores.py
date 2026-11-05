# api/utils/decoradores.py
import os
import jwt
from functools import wraps
from flask import request, g
from api.utils.excepciones_modelos import IdInexistenteError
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

            return func(*args, **kwargs)
        return wrapper
    return decorador

def token_requerido(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        encabezado = request.headers.get("Authorization", "")
        if not encabezado.startswith("Bearer "):
            raise TokenInvalidoError("Falta el token de autenticación")
        
        token = encabezado.split(" ", 1)[1].strip()
        secreto = os.getenv("JWT_SECRET")
        if not secreto:
            raise RuntimeError("Falta JWT_SECRET en el .env")
        
        try:
            payload = jwt.decode(token, secreto, algorithms=["HS256"])
            g.usuario_id = int(payload["sub"])
        except jwt.ExpiredSignatureError:
            raise TokenInvalidoError("El token ha expirado")
        except (jwt.InvalidTokenError, KeyError, ValueError):
            raise TokenInvalidoError("Token inválido")
        
        return func(*args, **kwargs)
    return wrapper

def verificar_propietario(modelo):
    """ Función para verificar si el usuario es propietario de lo que quiere modificar
    Toma como parámetro el modelo que se quiere modificar (Proyecto)
    Si el id del usuario no coincide con el propietario, lo rechaza con un 403
    Si es el propietario, sigue el funcionamiento normal
    """
    def decorador(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            id_recurso = kwargs.get("id")
            if id_recurso:
                recurso = modelo.mostrar_por_id(id_recurso)
                if not recurso:
                    raise IdInexistenteError("recurso", id_recurso)
                
                if recurso["id_usuario"] != g.usuario_id:
                    raise AccesoDenegadoError()
            return func(*args, **kwargs)
        return wrapper
    return decorador