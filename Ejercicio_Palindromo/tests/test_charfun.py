import sys
import unittest
from pathlib import Path

# Aseguramos que la raíz del proyecto esté en sys.path para importar src.modulo1.charfun
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.modulo1.charfun import esPalindromo


class TestEsPalindromo(unittest.TestCase):
    """
    Suite de pruebas unitarias parametrizadas para verificar el correcto
    funcionamiento de la función esPalindromo frente a casos válidos,
    casos límite y usos indebidos.
    """

    def test_palindromos_validos_parametrizados(self):
        """Comprueba frases y palabras palíndromas con espacios, mayúsculas, tildes y símbolos."""
        casos_validos = [
            ("reconocer", True),
            ("Reconocer", True),
            ("Anita lava la tina", True),
            ("Dábale arroz a la zorra el abad", True),
            ("¿Acaso hubo búhos acá?", True),
            ("Sé verlas al revés", True),
            ("Amó la paloma", True),
            ("No traces en ese cartón.", True),
            ("¡Arriba la birra!", True),
            ("A", True),
            ("7", True),
            ("12321", True),
            ("A1b2B1a", True),
            ("Señor, roñes", True),
        ]

        for cadena, esperado in casos_validos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), esperado)

    def test_no_palindromos_parametrizados(self):
        """Comprueba cadenas que no son palíndromas, incluyendo palabras con 'ñ'."""
        casos_no_palindromos = [
            ("python", False),
            ("Ciberseguridad", False),
            ("Esto no es un palíndromo", False),
            ("Pingüino", False),
            ("12345", False),
            ("ñan", False),  # Verifica que 'ñ' no se transforme erróneamente en 'n'
            ("caña", False),
        ]

        for cadena, esperado in casos_no_palindromos:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), esperado)

    def test_cadenas_vacias_y_solo_simbolos(self):
        """Comprueba que cadenas vacías, espacios o solo signos de puntuación devuelven False."""
        casos_vacios = [
            ("", False),
            ("   ", False),
            ("\t\n", False),
            ("¿¡.,;:!?", False),
            ("---", False),
        ]

        for cadena, esperado in casos_vacios:
            with self.subTest(cadena=cadena):
                self.assertEqual(esPalindromo(cadena), esperado)

    def test_entradas_erroneas_tipos_no_string(self):
        """
        Prepara la función para 'lo peor': verifica que pasar tipos distintos a str
        (None, int, float, bool, list, tuple, dict) devuelve False sin lanzar excepciones.
        """
        entradas_invalidas = [
            (None, False),
            (12321, False),
            (-121, False),
            (12.21, False),
            (True, False),
            (False, False),
            (["a", "n", "a"], False),
            (("o", "s", "o"), False),
            ({"cadena": "oso"}, False),
        ]

        for entrada, esperado in entradas_invalidas:
            with self.subTest(entrada=entrada):
                self.assertEqual(esPalindromo(entrada), esperado)


if __name__ == "__main__":
    unittest.main()