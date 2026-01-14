import os
import json

CONFIG_FILE = "config_bigotes.json"

def cargar_config():
    # Estructura dinámica: una lista de objetos con hora y mensaje
    default = {
        "alarmas": [
            {"hora": "10:00:00", "mensaje": "¡Hora de desayunar!"},
            {"hora": "14:00:00", "mensaje": "¡A comer!"}
        ],
        "nombre_mascota": "Bigotes"
    }
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            return json.load(f)
    return default

def guardar_config(datos):
    with open(CONFIG_FILE, "w") as f:
        json.dump(datos, f, indent=4)