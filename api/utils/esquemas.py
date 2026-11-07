import json
from pathlib import Path

#Función para cargar los schemas sin repetir el código en usuario, proyecto  y habilidad

def cargar_esquema_json(archivo_esquema):
    nombre_archivo = f"{archivo_esquema}.schema.json"
    #Arma la ruta del archivo esquema(parent.parent por que son dos carpetas arriba utils y api)
    schema_path = Path(__file__).resolve().parent.parent/"schemas"/nombre_archivo
    
    with open(schema_path, encoding = "utf-8") as f:
        return json.load(f)
    
    