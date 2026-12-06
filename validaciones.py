import re

def puede_votar(edad):
    """Devuelve True si la edad es de 18 años o más."""
    return edad >= 18

def es_palindromo(texto):
    """Comprueba si el texto es palíndromo ignorando espacios y mayúsculas."""
    texto = texto.replace(" ", "").lower()
    return texto == texto[::-1]

def es_email_valido(email):
    """Comprueba si el correo tiene un formato básico válido."""
    patron = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(patron, email))
