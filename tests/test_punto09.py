import unittest

from src.punto09_shannon import (
    entropia_shannon,
    frecuencias,
    probabilidades,
)


class TestShannon(unittest.TestCase):
    def test_texto_repetitivo_tiene_entropia_cero(self):
        self.assertAlmostEqual(entropia_shannon("AAAAAA"), 0.0)

    def test_dos_simbolos_equiprobables(self):
        self.assertAlmostEqual(entropia_shannon("ABAB"), 1.0)

    def test_cuatro_simbolos_equiprobables(self):
        self.assertAlmostEqual(entropia_shannon("ABCD"), 2.0)

    def test_texto_vacio(self):
        self.assertEqual(frecuencias(""), {})
        self.assertEqual(probabilidades(""), {})
        self.assertEqual(entropia_shannon(""), 0.0)

    def test_frecuencias(self):
        self.assertEqual(frecuencias("AAB"), {"A": 2, "B": 1})


if __name__ == "__main__":
    unittest.main()
