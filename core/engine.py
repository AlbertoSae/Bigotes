class PetEngine:
    @staticmethod
    def calcular_rebote(x_actual, ancho_pet, ancho_pantalla, dx_actual):
        nueva_dx = dx_actual
        if x_actual <= 0:
            nueva_dx = abs(dx_actual)
        elif x_actual + ancho_pet >= ancho_pantalla:
            nueva_dx = -abs(dx_actual)
        return nueva_dx

    @staticmethod
    def obtener_frase_alarma(hora_actual, config):
        # Recorremos la lista de alarmas dinámicamente
        for alarma in config.get("alarmas", []):
            if alarma["hora"] == hora_actual:
                return alarma["mensaje"]
        return None