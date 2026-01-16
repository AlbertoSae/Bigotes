def calcular_rebote(x_actual, ancho_pet, ancho_pantalla, dx_actual):
    if x_actual <= 0:
        return abs(dx_actual)
    elif x_actual + ancho_pet >= ancho_pantalla:
        return -abs(dx_actual)
    return dx_actual