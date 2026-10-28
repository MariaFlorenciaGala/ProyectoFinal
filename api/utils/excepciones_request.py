# api/utils/excepciones_request.py

class RequestError(Exception):
    """Excepción base para errores relacionados con la petición HTTP en sí,
    antes de llegar a la lógica."""
    pass


class CuerpoInvalidoError(RequestError):
    """El cuerpo de la petición no es JSON válido."""
    def __init__(self):
        super().__init__("El cuerpo de la petición debe ser JSON válido")


class DatosNoValidosError(RequestError):
    """El cuerpo es JSON, pero no cumple con el schema del recurso."""
    def __init__(self, detalle):
        super().__init__(f"Datos inválidos: {detalle}")


# ---------- Autenticación (todos responden 401) ----------

class AutenticacionError(Exception):
    """Excepción base para errores de autenticación (login y token JWT)."""
    pass


class TokenAusenteError(AutenticacionError):
    """No se envió el header Authorization: Bearer <token>."""
    def __init__(self):
        super().__init__("Falta el token de autenticación")


class TokenVencidoError(AutenticacionError):
    """El token es válido pero ya expiró."""
    def __init__(self):
        super().__init__("El token expiró, iniciá sesión nuevamente")
        

class TokenInvalidoError(AutenticacionError):
    """El token está mal formado o la firma no coincide."""
    def __init__(self):
        super().__init__("Token inválido")
        
        
class CredencialesInvalidasError(AutenticacionError):
    """El email no existe o la contraseña no coincide."""
    def __init__(self):
        super().__init__("Email o contraseña incorrectos")        