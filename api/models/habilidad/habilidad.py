from pathlib import Path
import json
from api.db.db_config import get_db_connection
from api.models.base import ModeloBase
from api.models.habilidad.habilidad_mapping import COLUMNA_DB
from api.utils.excepciones_modelos import IdInexistenteError, ColumnaUnicaDuplicadaError

#Cargar schema de habilidad
SCHEMA_PATH = Path(__file__).resolve().parent.parent.parent / "schemas" / "habilidad.schema.json"
with open(SCHEMA_PATH, encoding="utf-8") as f:
    HABILIDAD_SCHEMA = json.load(f)

class Habilidad(ModeloBase):
    schema = HABILIDAD_SCHEMA
    _columna_de = COLUMNA_DB


    # POST /habilidades
    @classmethod
    def crear_habilidad(cls, id_usuario, datos):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:
            # Extraemos los datos del JSON
            tipo = datos.get("tipo")
            id_item = datos.get("id_item_catalogo")
            nivel = datos.get("nivel")

            # Definimos en qué catálogo buscar para validar que exista
            tabla_catalogo = "lenguajes" if tipo == "lenguaje" else "tecnologias"

            # Validamos que el ID exista en el catálogo correspondiente
            cursor.execute(f"SELECT id FROM {tabla_catalogo} WHERE id = %s", (id_item,))
            if not cursor.fetchone():
                raise ValueError(f"El {tipo} con ID {id_item} no existe en el catálogo.")

            # Insertamos en la tabla unificada 'habilidades'
            query_insert = """
                INSERT INTO habilidades (id_usuario, tipo, id_item_catalogo, nivel)
                VALUES (%s, %s, %s, %s)
            """
            cursor.execute(query_insert, (id_usuario, tipo, id_item, nivel))
            connection.commit()
            
            return {
                "tipo": tipo,
                "id_item_catalogo": id_item,
                "nivel": nivel
            }

        except Exception as e:
            connection.rollback()
            # Error de clave primaria duplicada (código 1062 en MySQL)
            if hasattr(e, 'errno') and e.errno == 1062:
                raise ColumnaUnicaDuplicadaError(f"Ya tenés registrado este {tipo}.", id_item)
            raise e
        finally:
            cursor.close()
            connection.close()

    # GET /habilidades
    @classmethod
    def mostrar_habilidades_por_usuario(cls, id_usuario):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        try:            
            # Al estar unificado, con una sola consulta traemos todo
            query = """
                SELECT tipo, id_item_catalogo, nivel 
                FROM habilidades 
                WHERE id_usuario = %s
            """
            cursor.execute(query, (id_usuario,))            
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

            # UPDATE filtrando por usuario, tipo e ID
            query = """
                UPDATE habilidades 
                SET nivel = %s 
                WHERE id_usuario = %s AND tipo = %s AND id_item_catalogo = %s
            """
            cursor.execute(query, (nuevo_nivel, id_usuario, tipo, id_item))
            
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
            # DELETE filtrando por los 3 campos clave
            query = """
                DELETE FROM habilidades 
                WHERE id_usuario = %s AND tipo = %s AND id_item_catalogo = %s
            """
            cursor.execute(query, (id_usuario, tipo, id_item))
            
            if cursor.rowcount == 0:
                raise IdInexistenteError(f"Habilidad tipo {tipo}", id_item)
                
            connection.commit()

        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()


    @classmethod
    def obtener_por_usuario(cls, cur, usuario_id):
        sql = """
            SELECT 
                h.id, 
                c.nombre, 
                h.tipo, 
                h.nivel
            FROM habilidades h
            JOIN catalogo c ON h.id_item_catalogo = c.id
            WHERE h.usuario_id = %s;
        """
        cur.execute(sql, (usuario_id,))
        registros = cur.fetchall()
        
        lista_habilidades = []
        for fila in registros:
            lista_habilidades.append({
                "id": fila[0],
                "nombre": fila[1],
                "tipo": fila[2],
                "nivel": fila[3]
            })
            
        return lista_habilidades