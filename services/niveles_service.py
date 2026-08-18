from services.exceptions import ValidationError


def calcular_nivel(puntos_actuales, puntos_por_nivel, nivel_maximo):
    if puntos_actuales < 0:
        raise ValidationError("Los puntos actuales no pueden ser negativos.")
    if puntos_por_nivel <= 0:
        raise ValidationError("Los puntos por nivel deben ser mayores que cero.")
    if nivel_maximo < 1:
        raise ValidationError("El nivel maximo debe ser mayor o igual que uno.")

    nivel_calculado = (puntos_actuales // puntos_por_nivel) + 1
    return min(nivel_calculado, nivel_maximo)
