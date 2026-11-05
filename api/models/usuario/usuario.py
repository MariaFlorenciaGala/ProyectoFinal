# compara contraseña vs hash
from werkzeug.security import check_password_hash, generate_password_hash
from jsonschema import ValidationError

from api.db.db_config import get_db_connection
from api.models.base import ModeloBase
from api.models.usuario.usuario_mapping import COLUMNA_DB
from api.utils.excepciones_request import DatosNoValidosError
from api.utils.excepciones_auth import CredencialesInvalidasError, TokenInvalidoError, PasswordActualIncorrectaError
from api.utils.esquemas import cargar_esquema_json
from api.utils.validacion import validar_contra_schema


USUARIO_SCHEMA = cargar_esquema_json("usuario")
LOGIN_USUARIO_SCHEMA = cargar_esquema_json("usuario_login")
CAMBIO_PASSWORD_SCHEMA = cargar_esquema_json("cambio_password")

        
class Usuario(ModeloBase):
    schema = USUARIO_SCHEMA
    _columna_de = COLUMNA_DB   
        
    @classmethod
    def validar_login(cls, datos):
        return validar_contra_schema(datos, LOGIN_USUARIO_SCHEMA)
    
    #-------------Cambio de contraseña----------------
    @classmethod
    def validar_cambio_password(cls,datos):
        return validar_contra_schema(datos, CAMBIO_PASSWORD_SCHEMA)
    
    @classmethod
    def get_password_por_id(cls,id_usuario):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            "SELECT password FROM usuarios WHERE id = %s",
            (id_usuario,)
        )
        fila = cursor.fetchone()
        cursor.close()
        connection.close()
        return fila 
    
    @classmethod
    def set_password(cls, id_usuario, nueva_password):
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute(
            "UPDATE usuarios SET password = %s WHERE id = %s", 
            (generate_password_hash(nueva_password), id_usuario)
        )
        connection.commit()
        cursor.close()
        connection.close()
        
     
    
        
    # Sobrescribe el to_json del padre: le pide su versión y le saca el hash,
    # así nunca sale de la API.
    def to_json(self):   
        datos = super().to_json()
        datos.pop("password", None)    
        return datos
    
    @classmethod
    def verificar_credenciales(cls, email, password):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        
        fila = cursor.fetchone()
        
        cursor.close()
        connection.close()

        if fila is None or not check_password_hash(fila["password"], password):
            raise CredencialesInvalidasError()

        return Usuario(fila)     
    
    @classmethod
    def get_usuarios_publicos(cls):         
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True) 
        cursor.execute("SELECT id, nombre FROM usuarios ORDER BY nombre")
        datos = cursor.fetchall()
        cursor.close()
        connection.close()
        return datos
    
    @classmethod
    def cambiar_password(cls, id_usuario, password_actual, password_nueva):
        fila = cls.get_password_por_id(id_usuario)
        if fila is None:
            raise TokenInvalidoError("La cuenta ya no existe")

        if not check_password_hash(fila["password"], password_actual):
            raise PasswordActualIncorrectaError()

        if check_password_hash(fila["password"], password_nueva):
            raise DatosNoValidosError("La nueva contraseña debe ser distinta de la actual")

        cls.set_password(id_usuario, password_nueva)
        
    @classmethod
    def crear_usuario(cls, datos):
        valido, mensaje = cls.validar(datos)
        if not valido:
            raise ValidationError(mensaje)

        nombre = datos['nombre']
        email = datos['email']

        password_hasheada = generate_password_hash(datos['password'])

        connection = get_db_connection()
        cursor = connection.cursor()

        try:
            #Verificamos que el email no esté repetido
            cursor.execute("SELECT id FROM usuarios WHERE email = %s", (email,))
            if cursor.fetchone():
                raise ValueError("El email ya está registrado")

            # ahora si insertamos el usuario nuevo
            cursor.execute(
                "INSERT INTO usuarios (nombre, email, password) VALUES (%s, %s, %s)",
                (nombre, email, password_hasheada)
            )

            connection.commit()
            return True
        
        finally:
            cursor.close()
            connection.close()

    
