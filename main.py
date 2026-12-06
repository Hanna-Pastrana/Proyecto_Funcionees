from matematicas import area_circulo, perimetro_circulo, es_primo, factorial
from validaciones import puede_votar, es_palindromo, es_email_valido

print("===== PROYECTO DE FUNCIONES PYTHON =====")
print("\n--- FUNCIONES MATEMATICAS ---")
print("Area del circulo:", area_circulo(5))
print("Perimetro del circulo:", perimetro_circulo(5))
print("¿Es primo el 7?:", es_primo(7))
print("Factorial de 5:", factorial(5))

print("\n--- FUNCIONES DE VALIDACION ---")
print("¿Puede votar una persona de 20 años?:", puede_votar(20))
print("¿'Anita lava la tina' es palindromo?:", es_palindromo("Anita lava la tina"))
print("¿Es valido el correo?:", es_email_valido("usuario@gmail.com"))
print("\n===== FIN DEL PROGRAMA =====")
