import requests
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
    #esto es para el clima
    @staticmethod
    def obtener_clima(config):
        """
        Lógica de estados con prioridades:
        1. Rain (Si llueve)
        2. Cold (Temp < 15)
        3. Sun  (Si no llueve y temp entre 15 y 27)
        4. Hot  (Temp > 27)
        """
        api_key = config.get("api_weather")
        ciudad = config.get("ciudad", "Madrid")
        
        if not api_key:
            return "sun" # Caso por defecto si no hay API Key

        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={api_key}&units=metric"
            r = requests.get(url, timeout=5).json()
            
            if r.get("cod") == 200:
                temp = r["main"]["temp"]
                clima_principal = r["weather"][0]["main"].lower()
                
                # PRIORIDAD 1: Rain (Si el API reporta cualquier tipo de lluvia)
                if "rain" in clima_principal or "drizzle" in clima_principal or "thunderstorm" in clima_principal:
                    return "rain"
                
                # PRIORIDAD 2: Cold (Si no llueve y hace frío)
                if temp < 15:
                    return "cold"
                
                # PRIORIDAD 3: Sun (Estado por defecto / buen tiempo)
                # Si no llueve y la temperatura es agradable (entre 15 y 27)
                if 15 <= temp <= 27:
                    return "sun"
                
                # PRIORIDAD 4: Hot (Si hace más de 27 grados)
                if temp > 27:
                    return "hot"
                
                return "sun" # Por si acaso queda algún caso colgado
                
            return "sun"
        except Exception as e:
            print(f"Error consultando clima: {e}")
            return "sun"