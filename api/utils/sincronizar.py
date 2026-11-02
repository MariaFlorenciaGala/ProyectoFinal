import requests
from api.db.db_config import get_db_connection

def sincronizar_catalogos_local():
    """Sincroniza automáticamente los lenguajes y tecnologías de la API del profe 
       en la base de datos local para satisfacer las claves foráneas."""
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        #Sincronizar Lenguajes
        resp_lang = requests.get("https://carlosdevuni.pythonanywhere.com/api/v0/lenguajes", timeout=5)
        if resp_lang.status_code == 200:
            for item in resp_lang.json():
                cursor.execute(
                    "INSERT INTO lenguajes (id, nombre) VALUES (%s, %s) ON DUPLICATE KEY UPDATE nombre = %s",
                    (item["id"], item["nombre"], item["nombre"])
                )

        #Sincronizar Tecnologías
        resp_tec = requests.get("https://carlosdevuni.pythonanywhere.com/api/v0/tecnologias", timeout=5)
        if resp_tec.status_code == 200:
            for item in resp_tec.json():
                cursor.execute(
                    "INSERT INTO tecnologias (id, nombre, categoria) VALUES (%s, %s, %s) ON DUPLICATE KEY UPDATE nombre = %s, categoria = %s",
                    (item["id"], item["nombre"], item["categoria"], item["nombre"], item["categoria"])
                )

        connection.commit()
        cursor.close()
        connection.close()
        print("Catálogos sincronizados localmente con éxito")
    except Exception as e:
        print(f"Aviso: No se pudo sincronizar con la API del profesor al iniciar: {e}")