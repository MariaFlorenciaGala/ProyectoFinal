import mysql.connector
import logging
from api.db.db_config import get_db_connection
from api.services.profesor_api import pedir_api_profesor

logger = logging.getLogger("api")
if not logger.hasHandlers():
    manejador_archivo = logging.FileHandler("api.log", encoding="utf-8")
    manejador_archivo.setFormatter(logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s"))
    logger.addHandler(manejador_archivo)
    logger.setLevel(logging.INFO)

def sincronizar_catalogo():
    #Pide los lenguajes y las tecnologías a la API del profesor y los guarda
    #en la base de datos con el mismo id 

    conexion = get_db_connection()
    cursor = conexion.cursor()

    try:
        #Sincronizar las tecnologías de la api del profesor
        tecnologias = pedir_api_profesor("tecnologias")
        
        if tecnologias:
            sql_insertar_tecnologia = '''
                INSERT INTO tecnologias (id, nombre, categoria)
                VALUES (%s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    nombre = VALUES(nombre),
                    categoria = VALUES(categoria)
            '''
            for tecnologia in tecnologias:
                cursor.execute(sql_insertar_tecnologia, (tecnologia["id"], tecnologia["nombre"], tecnologia.get("categoria")))
            conexion.commit()
    except (mysql.connector.Error, Exception) as error_base_datos:
        conexion.rollback()
        logger.warning(f"No se pudieron sincronizar las tecnologías desde la API del profe: {error_base_datos}. Se mantiene el catálogo local.")


    try:
        #Sincronizar los lenguajes de la api del profe
        lenguajes = pedir_api_profesor("lenguajes")
        
        if lenguajes:
            sql_insertar_lenguaje = '''
                INSERT INTO lenguajes (id, nombre)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE
                nombre = VALUES(nombre)
            '''
            for lenguaje in lenguajes:
                cursor.execute(
                    sql_insertar_lenguaje, 
                    (lenguaje["id"], lenguaje["nombre"])
                )
            conexion.commit()

    except (mysql.connector.Error, Exception) as error_base_datos:
        conexion.rollback()
        logger.warning(f"No se pudieron sincronizar los lenguajes desde la API del profe: {error_base_datos}. Se mantiene el catálogo local.")

    finally:
        cursor.close()
        conexion.close()