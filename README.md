# Proyecto de Funciones en Python

## Descripción
Proyecto que reúne funciones matemáticas y de validación en módulos independientes.

## Módulo matematicas.py
- area_circulo(radio): calcula el área de un círculo.
- perimetro_circulo(radio): calcula el perímetro de un círculo.
- es_primo(n): comprueba si un número es primo.
- factorial(n): calcula el factorial de un número.

## Módulo validaciones.py
- puede_votar(edad): comprueba si la edad permite votar.
- es_palindromo(texto): comprueba si un texto es palíndromo ignorando espacios y mayúsculas.
- es_email_valido(email): comprueba un formato básico de correo electrónico.

## Programa principal
main.py importa y ejecuta ejemplos de las funciones.

## Pruebas
test_funciones.py contiene siete pruebas automatizadas con unittest.

## Ejecución
Programa principal: `python main.py`
Pruebas: `python -m unittest test_funciones.py`

## Lenguaje
Python 3
