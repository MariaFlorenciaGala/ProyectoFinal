# api/utils/excepciones_servicios.py

class APIProfesorError(Exception):
    """Excepción base para errores al comunicarse con la API del profesor."""
    def __init__(self, mensaje, status_externo=None):
        super().__init__(mensaje)
        self.status_externo = status_externo


class ConfiguracionAPIProfesorError(APIProfesorError):
    """Faltan datos de conexión en el .env."""
    def __init__(self):
        super().__init__("Faltan PROF_BASE_URL o PROF_KEY en el .env")


class ClaveInvalidaError(APIProfesorError):
    """401: la Grupo-Access-Key no es válida o no se envió."""
    def __init__(self):
        super().__init__("Grupo-Access-Key inválida o ausente", 401)


class RecursoNoEncontradoError(APIProfesorError):
    """404: el recurso pedido no existe en la API del profesor."""
    def __init__(self, recurso):
        super().__init__(f"El recurso '{recurso}' no existe en la API del profesor", 404)


class LimiteExcedidoError(APIProfesorError):
    """429: se superó el límite de 60 solicitudes por minuto."""
    def __init__(self):
        super().__init__("Límite de solicitudes excedido, intente nuevamente en unos segundos", 429)


class APIProfesorNoDisponibleError(APIProfesorError):
    """No hubo conexión o la API respondió con un error inesperado (ej: 500)."""
    def __init__(self, detalle):
        super().__init__(f"No se pudo comunicar con la API del profesor: {detalle}")