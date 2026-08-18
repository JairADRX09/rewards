def pedir_texto(mensaje, input_func=input):
    return input_func(mensaje).strip()


def pedir_entero(mensaje, default=None, input_func=input):
    valor = input_func(mensaje).strip()
    if not valor and default is not None:
        return default
    try:
        return int(valor)
    except ValueError as exc:
        raise ValueError("Debes escribir un numero entero.") from exc


def confirmar(mensaje, input_func=input):
    respuesta = input_func(f"{mensaje} [s/N]: ").strip().lower()
    return respuesta in {"s", "si", "y", "yes"}
