class AuthError(Exception):
    """Base de los errores de autenticación y autorización."""

class CredencialesInvalidasError(AuthError):
    def __init__(self):
        super().__init__("Credenciales inválidas")

class TokenInvalidoError(AuthError):
    pass

class AccesoDenegadoError(AuthError):
    def __init__(self):
        super().__init__("No tiene permisos para realizar esta acción")

class PasswordActualIncorrectaError(AuthError):
    def __init__(self):
        super().__init__("La contraseña actual es incorrecta")
