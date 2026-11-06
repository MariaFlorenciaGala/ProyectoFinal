from api.models.usuario.usuario import Usuario
from api.services import servicio_token
from api.utils.seguridad import verificar_password, hashear_password 
from api.utils.excepciones_auth import CredencialesInvalidasError, TokenInvalidoError, PasswordActualIncorrectaError
from api.utils.excepciones_request import DatosNoValidosError

def iniciar_sesion(email, password):
    email = email.strip().lower()
    
    # Busca solo los datos necesarios en la BD
    usuario = Usuario.buscar_por_email(email) 
    
    if usuario is None:
        raise CredencialesInvalidasError()
        
    if not verificar_password(usuario.password, password):
        raise CredencialesInvalidasError()

    token, expira_en = servicio_token.generar_token(usuario.id)

    return {
        "token": token,
        "tipoToken": "Bearer",
        "expiraEn": expira_en,
        "usuario": usuario.to_json(),
    }

def cambiar_password(usuario_id, password_actual, password_nueva):
    fila = Usuario.get_password_por_id(usuario_id)
    if fila is None:
        raise TokenInvalidoError("La cuenta ya no existe")   

    if not verificar_password(fila["password"], password_actual):
        raise PasswordActualIncorrectaError()

    if verificar_password(fila["password"], password_nueva):
        raise DatosNoValidosError("La nueva contraseña debe ser distinta de la actual")

    Usuario.set_password(usuario_id, password_nueva)