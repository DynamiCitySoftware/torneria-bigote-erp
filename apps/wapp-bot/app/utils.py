# apps/wapp-bot/app/utils.py
import re

def normalizar_telefono_argentino(telefono: str) -> str:
    """
    Normaliza un número de teléfono móvil de Argentina removiendo el '9' 
    después del código de país (54) si está presente, para alinearlo 
    con el formato de la lista blanca de pruebas de la API de Meta.
    Ejemplo: 5491153776443 -> 541153776443
    """
    # Limpiamos cualquier carácter no numérico
    solo_numeros = re.sub(r'\D', '', telefono)

    # Si empieza con '549', removemos el '9' para dejarlo como '54' + área + número
    if solo_numeros.startswith("549") and len(solo_numeros) >= 13:
        return "54" + solo_numeros[3:]
        
    return solo_numeros