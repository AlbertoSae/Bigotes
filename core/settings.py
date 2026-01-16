import os
import json

CONFIG_FILE = "config_bigotes.json"

def cargar_config( path=CONFIG_FILE):
    # Estructura dinámica con TODO lo que hemos añadido:
    default = {
        "nombre_mascota": "Bigotes",
        "api_weather": " ",    # <--- IMPORTANTE para el clima
        "ciudad": " ",   # <--- IMPORTANTE para el clima
        "alarmas": [ #Ejemplos
            {"hora": "10:00:00", "mensaje": "¡Hora de desayunar!"}, 
            {"hora": "14:00:00", "mensaje": "¡A comer!"}
        ]
    }
    
    if os.path.exists(path):
            try:
                with open(path, "r", encoding="utf-8") as f:
                    user_config = json.load(f)
                    default.update(user_config)
            except Exception as e:
                print(f"Error al leer configuración: {e}")

    if not isinstance(default.get("alarmas"), list):
            default["alarmas"] = []

    return default

def guardar_config(datos, path=CONFIG_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)
