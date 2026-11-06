from api.models.usuario.usuario import Usuario
from api.services import servicio_token
from api.utils.seguridad import verificar_password, hashear_password 
from api.utils.excepciones_auth import CredencialesInvalidasError, TokenInvalidoError, PasswordActualIncorrectaError
from api.utils.excepciones_request import DatosNoValidosError

def iniciar_sesion(email, password):
    # Usamos el método nativo que busca y valida la contraseña de una vez
    usuario = Usuario.verificar_credenciales(email, password)

    usuario_data = usuario.to_json() #convertimos el objeto usuario en un diccionario para poder enviarlo en la respuesta

    token, expira_en = servicio_token.generar_token(usuario_data["id"])

    return {
        "token": token,
        "tipoToken": "Bearer",
        "expiraEn": expira_en,
        "usuario": usuario_data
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