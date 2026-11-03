from pathlib import Path
import json
from api.db.db_config import get_db_connection
from api.models.base import ModeloBase
from api.models.habilidad.habilidad_mapping import COLUMNA_DB
from api.utils.excepciones_modelos import IdInexistenteError, ColumnaUnicaDuplicadaError
from api.utils.excepciones_request import DatosNoValidosError

#Cargar schema de habilidad
SCHEMA_PATH = Path(__file__).resolve().parent.parent.parent / "schemas" / "habilidad.schema.json"
with open(SCHEMA_PATH, encoding="utf-8") as f:
    HABILIDAD_SCHEMA = json.load(f)

# Según el tipo, en qué tabla se guarda y cómo se llama la columna del catálogo
TABLAS_POR_TIPO = {
    "lenguaje":   ("habilidades_lenguajes",   "id_lenguaje"),
    "tecnologia": ("habilidades_tecnologias", "id_tecnologia"),
}

class Habilidad(ModeloBase):
    schema = HABILIDAD_SCHEMA
    _columna_de = COLUMNA_DB


    # POST /habilidades
    @classmethod
    def crear_habilidad(cls, id_usuario, datos):
        tipo = datos["tipo"]
        id_item = datos["id_item_catalogo"]
        nivel = datos["nivel"]
        tabla, columna = TABLAS_POR_TIPO[tipo]
        
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            #Guardamos la habilidad la FOREIGN KEY valida que el id exista.
            cursor.execute(
                f"INSERT INTO {tabla} (id_usuario, {columna}, nivel) VALUES (%s, %s, %s)",
                (id_usuario, id_item, nivel)
                )
            connection.commit()
            
            return {
                "tipo": tipo,
                "id_item_catalogo": id_item,
                "nivel": nivel
            }

        except Exception as e:
            #Deshacé todo lo que se intentó hacer en la base.
            connection.rollback()
            #Fijate si el error tiene número. Si lo tiene, guardalo en errno. Si no, poné None
            errno = getattr(e, "errno", None)
            if errno == 1062:   # clave primaria repetida: ya la tiene
                raise ColumnaUnicaDuplicadaError("id_item_catalogo", id_item)
            if errno == 1452:   # FOREIGN KEY: ese id no existe en el catálogo
                raise DatosNoValidosError(f"No existe el {tipo} con id {id_item}")
            raise
        finally:
            cursor.close()
            connection.close()

    # GET /habilidades
    @classmethod
    def mostrar_habilidades_por_usuario(cls, id_usuario):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:            
             # Junta las habilidades de las dos tablas Y hace JOIN para traer el nombre del catálogo
            query = """
                SELECT 'lenguaje' AS tipo, hl.id_lenguaje AS id_item_catalogo, hl.nivel, l.nombre AS item_nombre
                FROM habilidades_lenguajes hl
                JOIN lenguajes l ON hl.id_lenguaje = l.id
                WHERE hl.id_usuario = %s
                UNION ALL
                SELECT 'tecnologia', ht.id_tecnologia, ht.nivel, t.nombre AS item_nombre
                FROM habilidades_tecnologias ht
                JOIN tecnologias t ON ht.id_tecnologia = t.id
                WHERE ht.id_usuario = %s
                """
            cursor.execute(query, (id_usuario, id_usuario))                  
            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()


    # PUT /habilidades
    @classmethod
    def actualizar_nivel(cls, id_usuario, datos):
        connection = get_db_connection()
        cursor = connection.cursor()
        
        try:
            tipo = datos.get("tipo")
            id_item = datos.get("id_item_catalogo")
            nuevo_nivel = datos.get("nivel")

            tabla, columna = TABLAS_POR_TIPO[tipo]

            # UPDATE en la tabla que corresponde al tipo
            #AND tipo = %s: ya no hace falta, porque la tabla misma ya es “de lenguajes” o “de tecnologías”.
            query = f"""
                UPDATE {tabla}
                SET nivel = %s
                WHERE id_usuario = %s AND {columna} = %s
            """
            cursor.execute(query, (nuevo_nivel, id_usuario, id_item))
            
            # Si rowcount es 0, no se encontró ese registro
            if cursor.rowcount == 0:
                raise IdInexistenteError(f"Habilidad tipo {tipo}", id_item)
                
            connection.commit()
            return {"mensaje": "Nivel actualizado correctamente", "nuevo_nivel": nuevo_nivel}

        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()
    
    # DELETE /habilidades
    @classmethod
    def eliminar(cls, id_usuario, tipo, id_item):
        connection = get_db_connection()
        cursor = connection.cursor()
        
        try:
            tabla, columna = TABLAS_POR_TIPO[tipo]

            # DELETE en la tabla que corresponde al tipo
            query = f"""
                DELETE FROM {tabla}
                WHERE id_usuario = %s AND {columna} = %s
            """
            cursor.execute(query, (id_usuario, id_item))
            
            
            if cursor.rowcount == 0:
                raise IdInexistenteError(f"Habilidad tipo {tipo}", id_item)
                
            connection.commit()

        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()
