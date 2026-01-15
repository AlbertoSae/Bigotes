import os
import json

CONFIG_FILE = "config_bigotes.json"

def cargar_config():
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
    
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                config_usuario = json.load(f)
                # Usamos update para que si ya existen datos no se borren, 
                # pero si faltan las llaves nuevas (como la del clima), se añadan.
                default.update(config_usuario)
                return default
        except Exception as e:
            print(f"Error al leer configuración: {e}")
            return default
            
    return default

def guardar_config(datos):
    # Añadimos encoding utf-8 para que no de error con tildes o la ñ
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4, ensure_ascii=False)