from core.movement import calcular_rebote
from core.alarms import obtener_frase_alarma
from core.weather import obtener_clima

class PetEngine:
    def __init__(self, config):
        self.config = config

    def update_movement(self, x, ancho_pet, ancho_pantalla, dx):
        return calcular_rebote(x, ancho_pet, ancho_pantalla, dx)

    def check_alarm(self, hora_actual):
        return obtener_frase_alarma(hora_actual, self.config)

    def get_weather_state(self):
        return obtener_clima(self.config)
