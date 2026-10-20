from api.models.base import ModeloBase
from api.db.db_config import get_db_connection
from api.models.proyecto.proyecto_mapping import COLUMNA_DB
import json
from pathlib import Path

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
            if "lenguajes" in datos:
                for id_lenguaje in datos["lenguajes"]:
                    cursor.execute(
                        "INSERT INTO proyecto_lenguajes (id_proyecto, id_lenguaje) VALUES (%s, %s)",
                        (id_nuevo_proyecto, id_lenguaje)
                    )
            
            # Insertar relaciones proyecto_tecnologias
            if "tecnologias" in datos:
                for id_tecnologia in datos["tecnologias"]:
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