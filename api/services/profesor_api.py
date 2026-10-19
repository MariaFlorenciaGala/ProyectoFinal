# api/services/profesor_api.py
import os
import logging
import requests

from api.utils.excepciones_servicios import (
    ConfiguracionAPIProfesorError, ClaveInvalidaError, RecursoNoEncontradoError,
    LimiteExcedidoError, APIProfesorNoDisponibleError,
)

#logger es donde se anotan los errores. __name__ hace que cada anotación diga de qué archivo vino.
logger = logging.getLogger(__name__)

RECURSOS_VALIDOS = ("lenguajes", "tecnologias")


def pedir_api_profesor(recurso):
    """Pide 'lenguajes' o 'tecnologias' a la API del profesor y devuelve la lista."""
    if recurso not in RECURSOS_VALIDOS:
        raise RecursoNoEncontradoError(recurso)

    
    url_base = os.getenv("PROF_BASE_URL")
    clave = os.getenv("PROF_KEY")
    if not url_base or not clave:
        raise ConfiguracionAPIProfesorError()

    url = f"{url_base.rstrip('/')}/{recurso}"
    try:
        respuesta = requests.get(
            url,
            headers={"Grupo-Access-Key": clave, "Accept": "application/json"},
            timeout=10,
        )
    except requests.RequestException as error:
        logger.error("API del profesor: no se pudo conectar a %s (%s)", url, error)
        raise APIProfesorNoDisponibleError(str(error)) from error

    if respuesta.status_code == 200:
        return respuesta.json()

    if respuesta.status_code == 401:
        error = ClaveInvalidaError()
    elif respuesta.status_code == 404:
        error = RecursoNoEncontradoError(recurso)
    elif respuesta.status_code == 429:
        error = LimiteExcedidoError()
    else:
        error = APIProfesorNoDisponibleError(f"Respondió {respuesta.status_code}")

    logger.error("API del profesor: GET %s -> %s: %s", url, respuesta.status_code, error)
    raise error