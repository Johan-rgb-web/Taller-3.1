import unittest

from src.punto07_tablas_verdad import (
    evaluar_expresion,
    expresion_1,
    expresion_2,
    expresion_3,
    generar_tabla,
)


class TestTablasVerdad(unittest.TestCase):
    def test_tabla_tiene_16_filas(self):
        self.assertEqual(len(generar_tabla(expresion_1)), 16)

    def test_primera_expresion(self):
        valores = {"A": False, "B": False, "C": False, "D": False}
        self.assertTrue(evaluar_expresion(expresion_1, valores))

    def test_segunda_expresion(self):
        valores = {"A": True, "B": False, "C": True, "D": False}
        self.assertTrue(evaluar_expresion(expresion_2, valores))

    def test_tercera_expresion(self):
        valores = {"A": True, "B": False, "C": False, "D": True}
        self.assertFalse(evaluar_expresion(expresion_3, valores))

    def test_variables_faltantes(self):
        with self.assertRaises(ValueError):
            evaluar_expresion(expresion_1, {"A": True})


if __name__ == "__main__":
    unittest.main()
