import unittest
from matematicas import area_circulo, perimetro_circulo, es_primo, factorial
from validaciones import puede_votar, es_palindromo, es_email_valido

class PruebasMatematicas(unittest.TestCase):
    def test_area_circulo(self):
        self.assertAlmostEqual(area_circulo(2), 12.5663706, places=6)
    def test_perimetro_circulo(self):
        self.assertAlmostEqual(perimetro_circulo(2), 12.5663706, places=6)
    def test_es_primo(self):
        self.assertTrue(es_primo(7))
        self.assertFalse(es_primo(8))
    def test_factorial(self):
        self.assertEqual(factorial(5), 120)

class PruebasValidaciones(unittest.TestCase):
    def test_puede_votar(self):
        self.assertTrue(puede_votar(18))
        self.assertFalse(puede_votar(16))
    def test_es_palindromo(self):
        self.assertTrue(es_palindromo("Anita lava la tina"))
        self.assertFalse(es_palindromo("Hola mundo"))
    def test_es_email_valido(self):
        self.assertTrue(es_email_valido("usuario@gmail.com"))
        self.assertFalse(es_email_valido("correo incorrecto"))

if __name__ == "__main__":
    unittest.main()
