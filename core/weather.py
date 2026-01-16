import requests

def obtener_clima(config):
    """
    Prioridades:
        1. Rain (Si llueve)
        2. Cold (Temp < 15)
        3. Sun  (Si no llueve y temp entre 15 y 27)
        4. Hot  (Temp > 27)
    """
    api_key = config.get("api_weather", "")
    ciudad = config.get("ciudad", "Madrid")

    if not api_key:
        return "sun"

    try:
        url = (
            "http://api.openweathermap.org/data/2.5/weather"
            f"?q={ciudad}&appid={api_key}&units=metric"
        )
        r = requests.get(url, timeout=5).json()

        if r.get("cod") != 200:
            return "sun"

        temp = r["main"]["temp"]
        clima = r["weather"][0]["main"].lower()

        if any(x in clima for x in ("rain", "drizzle", "thunderstorm")):
            return "rain"

        if temp < 15:
            return "cold"

        if temp > 27:
            return "hot"

        return "sun"

    except Exception as e:
        print(f"Error consultando clima: {e}")
        return "sun"
