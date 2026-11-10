from api.db.db_config import get_db_connection

class Portfolio:
    @classmethod
    def obtener_completo(cls, id_usuario):
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        try:
            # toma el nombre del usuario
            cursor.execute("SELECT nombre, bio, email FROM usuarios WHERE id = %s", (id_usuario,))
            usuario = cursor.fetchone()            
            if not usuario:
                return None

            # obtener habilidades
            cursor.execute("""
                SELECT l.nombre, hl.nivel
                FROM habilidades_lenguajes hl
                JOIN lenguajes l ON hl.id_lenguaje = l.id
                WHERE hl.id_usuario = %s
            """, (id_usuario,))
            lenguajes = cursor.fetchall()

            cursor.execute("""
                SELECT t.nombre, t.categoria, ht.nivel
                FROM habilidades_tecnologias ht
                JOIN tecnologias t ON ht.id_tecnologia = t.id
                WHERE ht.id_usuario = %s
            """, (id_usuario,))
            tecnologias = cursor.fetchall()

            # obtener proyectos
            cursor.execute("""
                SELECT id, nombre, descripcion, etapa, fecha_creacion, fecha_fin, fecha_limite, fecha_actualizacion
                FROM proyectos WHERE id_usuario = %s
            """, (id_usuario,))
            proyectos = cursor.fetchall()

            for proyecto in proyectos:
                # tomar links
                cursor.execute("SELECT tipo, url FROM links WHERE id_proyecto = %s", (proyecto['id'],))
                proyecto['links'] = cursor.fetchall()
                
                # buscar tecnologías
                cursor.execute("""
                    SELECT t.nombre 
                    FROM proyecto_tecnologias pt
                    JOIN tecnologias t ON pt.id_tecnologia = t.id
                    WHERE pt.id_proyecto = %s
                """, (proyecto['id'],))
                # se guarda como una lista de strings
                proyecto['tecnologias'] = [fila['nombre'] for fila in cursor.fetchall()]

                # lo mismo de arriba pero para lenguajes
                cursor.execute("""
                    SELECT t.nombre 
                    FROM proyecto_lenguajes pt
                    JOIN lenguajes t ON pt.id_lenguaje = t.id
                    WHERE pt.id_proyecto = %s
                """, (proyecto['id'],))
                # se guarda como una lista de strings
                proyecto['lenguajes'] = [fila['nombre'] for fila in cursor.fetchall()]

            # armar json
            return {
                "usuario": usuario,
                "habilidades": {
                    "lenguajes": lenguajes,
                    "tecnologias": tecnologias
                },
                "proyectos": proyectos
            }

        finally:
            cursor.close()
            connection.close()