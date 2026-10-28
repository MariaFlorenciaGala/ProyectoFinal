import json
from pathlib import Path
# compara contraseña vs hash
from werkzeug.security import check_password_hash, generate_password_hash
from jsonschema import validate, ValidationError, FormatChecker


from api.db.db_config import get_db_connection
from api.models.base import ModeloBase
from api.models.usuario.usuario_mapping import COLUMNA_DB
from api.utils.excepciones_request import CredencialesInvalidasError

SCHEMA_PATH = Path(__file__).resolve().parent.parent.parent / "schemas" / "usuario.schema.json"
LOGIN_SCHEMA_PATH = Path(__file__).resolve().parent.parent.parent / "schemas" / "usuario_login.schema.json"

with open(SCHEMA_PATH, encoding="utf-8") as f:
    USUARIO_SCHEMA = json.load(f)
      
with open(LOGIN_SCHEMA_PATH, encoding="utf-8") as g:
    LOGIN_USUARIO_SCHEMA = json.load(g)
        
class Usuario(ModeloBase):
    schema = USUARIO_SCHEMA
    #No sé por que es _de pero el modelo base dice asi por eso lo dejo asi
    _columna_de = COLUMNA_DB   
        
    @classmethod
    def validar_login(cls, datos):
        try:
            validate(instance=datos, 
                     schema=LOGIN_USUARIO_SCHEMA, 
                     format_checker=FormatChecker())
            return True, None
        except ValidationError as error:
            return False, error.message
        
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

