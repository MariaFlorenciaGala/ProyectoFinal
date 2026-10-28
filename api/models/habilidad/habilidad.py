from pathlib import Path
import json
from api.db.db_config import get_db_connection
from api.models.base import ModeloBase
from api.models.habilidad.habilidad_mapping import COLUMNA_DB
from api.utils.excepciones_modelos import IdInexistenteError

#Cargar schema de habilidad
SCHEMA_PATH = Path(__file__).resolve().parent.parent.parent / "schemas" / "habilidad.schema.json"
with open(SCHEMA_PATH, encoding="utf-8") as f:
    HABILIDAD_SCHEMA = json.load(f)

class Habilidad(ModeloBase):
    schema = HABILIDAD_SCHEMA
    _columna_de = COLUMNA_DB

    @classmethod
    def crear_habilidad(cls, id_usuario, datos):

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            #Extraemos los datos del JSON
            tipo = datos.get("tipo")
            id_item = datos.get("id_item_catalogo")
            nivel = datos.get("nivel")

            # Definimos qué tablas y columnas usar según el tipo
            if tipo == "lenguaje":
                tabla_catalogo = "lenguajes"
                tabla_destino = "habilidades_lenguajes"
                columna_fk = "id_lenguaje"
            else:
                tabla_catalogo = "tecnologias"
                tabla_destino = "habilidades_tecnologias"
                columna_fk = "id_tecnologia"

            # 3. Validamos que el ítem exista realmente en el catálogo
            cursor.execute(f"SELECT id FROM {tabla_catalogo} WHERE id = %s", (id_item,))
            if not cursor.fetchone():
                raise ValueError(f"El {tipo} con ID {id_item} no existe en el catálogo.")

            # 4. Insertamos la habilidad (o actualizamos si ya existía para evitar un choque de Primary Key)
            query_insert = f"""
                INSERT INTO {tabla_destino} (id_usuario, {columna_fk}, nivel)
                VALUES (%s, %s, %s)
            """
            cursor.execute(query_insert, (id_usuario, id_item, nivel))
            
            connection.commit()
            
            # 5. Como no hay un ID autoincremental, devolvemos un diccionario con los datos confirmados
            return {
                "tipo": tipo,
                "id_item_catalogo": id_item,
                "nivel": nivel
            }

        except Exception as e:
            connection.rollback()
            # Si el error es de clave primaria duplicada (código 1062 en MySQL)
            if hasattr(e, 'errno') and e.errno == 1062:
                raise ValueError(f"Ya tenés registrado este {tipo} en tus habilidades.")
            raise e
        finally:
            cursor.close()
            connection.close()


    @classmethod
    def mostrar_habilidades_por_usuario(cls, id_usuario):

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:            
            #Buscamos en la tabla de lenguajes 
            #y renombramos id_lenguaje como id_item_catalogo para que coincida con el JSON Schema
            cursor.execute("SELECT 'lenguaje' AS tipo, id_lenguaje AS id_item_catalogo, nivel FROM habilidades_lenguajes WHERE id_usuario = %s", (id_usuario,))             
            
            lenguajes_encontrados = cursor.fetchall()

            #ahora lo mismo en la tabla de tecnologías
            cursor.execute("SELECT 'tecnologia' AS tipo, id_tecnologia AS id_item_catalogo, nivel FROM habilidades_tecnologias WHERE id_usuario = %s", (id_usuario,))

            tecnologias_encontradas = cursor.fetchall()
            
            #Devolvemos la lista completa de habilidades
            return lenguajes_encontrados + tecnologias_encontradas

        finally:
            cursor.close()
            connection.close()