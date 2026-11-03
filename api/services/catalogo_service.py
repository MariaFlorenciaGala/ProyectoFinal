import mysql.connector
from api.db.db_config import get_db_connection
from api.services.profesor_api import pedir_api_profesor


def sincronizar_catalogo():
    #Pide los lenguajes y las tecnologías a la API del profesor y los guarda
    #en la base de datos con el mismo id y si la API del profe devuelve None, no se borra nada
    #y se sigue con la copia que ya había.
    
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
        else:
            print("No se pudieron obtener las tecnologias de la API. Se mantiene el catálogo local.")

        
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
        else:
            print("No se pudieron obtener los lenguajes de la API. Se mantiene el catálogo local.")

    except mysql.connector.Error as error_base_datos:
        print(f"Error de base de datos en sincronización: {error_base_datos}")

    except Exception as error_inesperado:
        print(f"Error inesperado en sincronización: {error_inesperado}")
    
    finally:

        cursor.close()
        conexion.close()