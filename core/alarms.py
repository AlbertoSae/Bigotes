def obtener_frase_alarma(hora_actual, config):
    for alarma in config.get("alarmas", []):
        if alarma.get("hora") == hora_actual:
            return alarma.get("mensaje")
    return None
