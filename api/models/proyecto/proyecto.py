from api.models.base import ModeloBase
from api.db.db_config import get_db_connection
from api.models.proyecto.proyecto_mapping import COLUMNA_DB
import json
from pathlib import Path
from api.utils.excepciones_modelos import IdInexistenteError, PermisoDenegadoError

# Cargar schema
SCHEMA_PATH = Path(__file__).resolve().parent.parent.parent / "schemas" / "proyecto.schema.json"
with open(SCHEMA_PATH, encoding="utf-8") as f:
    PROYECTO_SCHEMA = json.load(f)

class Proyecto(ModeloBase):
    schema = PROYECTO_SCHEMA    
    _columna_de = COLUMNA_DB

    @classmethod
    def post_proyecto(cls, datos):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        try:
            # Insertar el registro principal en proyectos
            columnas_principales = ['id_usuario', 'nombre', 'descripcion', 'etapa', 'fecha_creacion', 'fecha_fin', 'fecha_limite']
            valores_principales = [datos.get(col) for col in columnas_principales]
            
            cursor.execute("""
                INSERT INTO proyectos (id_usuario, nombre, descripcion, etapa, fecha_creacion, fecha_fin, fecha_limite)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, valores_principales)

            # aux para los if
            id_nuevo_proyecto = cursor.lastrowid
            
            # Insertar relaciones proyecto_lenguajes
            if "lenguajes_ids" in datos:
                for id_lenguaje in datos["lenguajes_ids"]:
                    cursor.execute(
                        "INSERT INTO proyecto_lenguajes (id_proyecto, id_lenguaje) VALUES (%s, %s)",
                        (id_nuevo_proyecto, id_lenguaje)
                    )
            
            # Insertar relaciones proyecto_tecnologias
            if "tecnologias_ids" in datos:
                for id_tecnologia in datos["tecnologias_ids"]:
                    cursor.execute(
                        "INSERT INTO proyecto_tecnologias (id_proyecto, id_tecnologia) VALUES (%s, %s)",
                        (id_nuevo_proyecto, id_tecnologia)
                    )

            # Insertar en tabla links
            if "links" in datos:
                for link in datos["links"]:
                    cursor.execute(
                        "INSERT INTO links (id_proyecto, tipo, url) VALUES (%s, %s, %s)",
                        (id_nuevo_proyecto, link["tipo"], link["url"])
                    )

            # Confirmamos los cambios en la base de datos
            connection.commit()
            
            # Recuperamos el proyecto creado para devolverlo en el JSON de respuesta
            cursor.execute("SELECT * FROM proyectos WHERE id = %s", (id_nuevo_proyecto,))
            proyecto_creado = cursor.fetchone()
            return proyecto_creado
            
        except Exception as e:
            # Si algo falla se revierte todo y se lanza exepción 
            connection.rollback()
            raise e
            
        finally:
            cursor.close()
            connection.close()

    @classmethod
    def mostrar_todos(cls):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM proyectos")
            return cursor.fetchall()
        finally:
            cursor.close()
            connection.close()

    @classmethod
    def mostrar_por_id(cls, id_proyecto):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM proyectos WHERE id = %s", (id_proyecto,))
            resultado = cursor.fetchone()
            
            if not resultado:
                raise IdInexistenteError("Proyecto", id_proyecto)
                
            return resultado
        finally:
            cursor.close()
            connection.close()
    
    # Verifica que el proyecto exista (404) y que sea del usuario logueado (403)
    @staticmethod
    def _verificar_dueno(cursor, id_proyecto, usuario_id):
        cursor.execute("SELECT id_usuario FROM proyectos WHERE id = %s", (id_proyecto,))
        fila = cursor.fetchone()

        if fila is None:
            raise IdInexistenteError("Proyecto", id_proyecto)

        if fila["id_usuario"] != usuario_id:
            raise PermisoDenegadoError("proyecto", id_proyecto)
        
    @classmethod
    def eliminar(cls, id_proyecto, usuario_id):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        try:
            cls._verificar_dueno(cursor, id_proyecto, usuario_id)           
            cursor.execute("DELETE FROM proyectos WHERE id = %s", (id_proyecto,))
            connection.commit()
            
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()
            
    @classmethod
    def actualizar(cls, id_proyecto, datos, usuario_id):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        try:
            cls._verificar_dueno(cursor, id_proyecto, usuario_id)
            # actualiza la tabla principal
            columnas = ['nombre', 'descripcion', 'etapa', 'fecha_fin', 'fecha_limite']
            valores = [datos.get(col) for col in columnas]
            valores.append(id_proyecto) # where

            cursor.execute("""
                UPDATE proyectos 
                SET nombre = %s, descripcion = %s, etapa = %s, fecha_fin = %s, fecha_limite = %s
                WHERE id = %s
            """, valores)

            # actualizar relaciones, se elimina lo que estaba y se pone lo nuevo
            if "lenguajes_ids" in datos:
                cursor.execute("DELETE FROM proyecto_lenguajes WHERE id_proyecto = %s", (id_proyecto,))
                for id_lenguaje in datos["lenguajes_ids"]:
                    cursor.execute(
                        "INSERT INTO proyecto_lenguajes (id_proyecto, id_lenguaje) VALUES (%s, %s)",
                        (id_proyecto, id_lenguaje)
                    )

            if "tecnologias_ids" in datos:
                cursor.execute("DELETE FROM proyecto_tecnologias WHERE id_proyecto = %s", (id_proyecto,))
                for id_tecnologia in datos["tecnologias_ids"]:
                    cursor.execute(
                        "INSERT INTO proyecto_tecnologias (id_proyecto, id_tecnologia) VALUES (%s, %s)",
                        (id_proyecto, id_tecnologia)
                    )

            if "links" in datos:
                cursor.execute("DELETE FROM links WHERE id_proyecto = %s", (id_proyecto,))
                for link in datos["links"]:
                    cursor.execute(
                        "INSERT INTO links (id_proyecto, tipo, url) VALUES (%s, %s, %s)",
                        (id_proyecto, link["tipo"], link["url"])
                    )

            connection.commit()
            
            # devuelve la actualización
            cursor.execute("SELECT * FROM proyectos WHERE id = %s", (id_proyecto,))
            return cursor.fetchone()
            
        except Exception as e:
            connection.rollback()
            raise e
            
        finally:
            cursor.close()
            connection.close()