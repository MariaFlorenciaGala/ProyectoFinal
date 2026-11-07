from api.utils.excepciones_modelos import IdInexistenteError
from api.utils.seguridad import verificar_password, hashear_password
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

    
    #------------- Cambio de contraseña ----------------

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
            (hashear_password(nueva_password), id_usuario)
        )
        connection.commit()
        cursor.close()
        connection.close()
        
        
    # Sobrescribe el to_json del padre: le pide su versión y le saca el hash,
    # así nunca sale de la API.
    def to_json(self):   
        #ya no nececitamos el .pop("passworsd") porque lo implementamos en base.py    
        return super().to_json()

    
    @classmethod
    def verificar_credenciales(cls, email, password):
        email = email.strip().lower()
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        
        datos_obtenidos = cursor.fetchone()
        
        cursor.close()
        connection.close()

        if datos_obtenidos is None or not verificar_password(datos_obtenidos["password"], password):
            raise CredencialesInvalidasError()

        return Usuario(datos_obtenidos)     



    
    @classmethod
    def cambiar_password(cls, id_usuario, password_actual, password_nueva):
        fila = cls.get_password_por_id(id_usuario)
        if fila is None:
            raise TokenInvalidoError("La cuenta ya no existe")

        if not verificar_password(fila["password"], password_actual):
            raise PasswordActualIncorrectaError()

        if verificar_password(fila["password"], password_nueva):
            raise DatosNoValidosError("La nueva contraseña debe ser distinta de la actual")

        cls.set_password(id_usuario, password_nueva)



     # -------------------------- CRUD --------------------------

    @classmethod
    def registrar(cls, datos):
        email = datos["email"].strip().lower()
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO usuarios (nombre, email, password) VALUES (%s, %s, %s)",
            (datos["nombre"], email, hashear_password(datos["password"])))
        
        nuevo_id = cursor.lastrowid
        connection.commit()
        cursor.close()
        connection.close()
        return nuevo_id
    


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
    def buscar_por_id(cls, id_usuario):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute(
            f"SELECT {cls._columnas_select} FROM usuarios WHERE id = %s",
            (id_usuario,)
        )
        datos_obtenidos = cursor.fetchone()
        cursor.close()
        connection.close()

        if datos_obtenidos is None:
            raise IdInexistenteError("Usuario", id_usuario)

        return Usuario(datos_obtenidos)



    @classmethod
    def actualizar(cls, id_usuario, datos):
        nombre = datos.get("nombre")
        #bio = datos.get("bio")     #ESTÁ COMENTADO HASTA QUE SER LO ARREGLE, 
                                    #PARA Q NO ME TIREN ERRORES LAS DEMÁS PRUEBAS
                                    #  
        campos = []
        valores = []
        
        if nombre is not None:
            campos.append("nombre = %s")
            valores.append(nombre)
        #if bio is not None:
        #    campos.append("bio = %s")
        #    valores.append(bio)
            
        if not campos:
            raise DatosNoValidosError("No se enviaron campos válidos para actualizar")
            
        valores.append(id_usuario)
        query = f"UPDATE usuarios SET {', '.join(campos)} WHERE id = %s"
        
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute(query, valores)
        connection.commit()
        
        cursor.execute(
            f"SELECT {cls._columnas_select} FROM usuarios WHERE id = %s",
            (id_usuario,)
        )
        datos_obtenidos = cursor.fetchone()
        
        if datos_obtenidos is None:
            raise IdInexistenteError("Usuario", id_usuario)

        cursor.close()
        connection.close()    
        return Usuario(datos_obtenidos)

        


    @classmethod
    def eliminar_usuario(cls, id_usuario):
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute(
            "DELETE FROM usuarios WHERE id = %s",
            (id_usuario,)
        )
        datos_afectados = cursor.rowcount
        connection.commit()
        cursor.close()
        connection.close()
        
        if datos_afectados == 0:
            from api.utils.excepciones_request import IdInexistenteError
            raise IdInexistenteError("Usuario", id_usuario)
        return True



    @classmethod
    def buscar_por_email(cls, email):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
        datos_obtenidos = cursor.fetchone()
        cursor.close()
        connection.close()

        if datos_obtenidos:
            return Usuario(datos_obtenidos)
        return None  
    
