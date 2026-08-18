import platform
import time


def reproducir_aplausos(duracion_segundos=1.5):
    if platform.system() != "Windows":
        return False

    try:
        import winsound
    except ImportError:
        return False

    fin = time.monotonic() + duracion_segundos
    while time.monotonic() < fin:
        winsound.MessageBeep(winsound.MB_ICONASTERISK)
        time.sleep(0.25)
    return True


def notificar_subida_nivel(logro, output=print, sound_player=reproducir_aplausos):
    output("")
    output("==============================")
    output(f" SUBISTE AL NIVEL {logro.nivel_actual}")
    output(f" {logro.nombre}")
    output("==============================")
    try:
        sound_player()
    except Exception:
        return False
    return True
