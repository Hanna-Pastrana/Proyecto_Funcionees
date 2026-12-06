import math

def area_circulo(radio):
    """Calcula el área de un círculo."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo")
    return math.pi * radio ** 2

def perimetro_circulo(radio):
    """Calcula el perímetro de un círculo."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo")
    return 2 * math.pi * radio

def es_primo(n):
    """Devuelve True si n es primo y False en caso contrario."""
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def factorial(n):
    """Calcula el factorial de un número entero no negativo."""
    if n < 0:
        raise ValueError("No existen factoriales negativos")
    resultado = 1
    for i in range(1, n + 1):
        resultado *= i
    return resultado
