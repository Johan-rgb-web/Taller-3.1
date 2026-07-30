import unittest

from src.punto08_simplificacion import (
    simplificar,
    verificar_equivalencia,
)


class TestSimplificacion(unittest.TestCase):
    def test_caso_sugerido_equivale_a_c(self):
        minterminos = [1, 3, 5, 7]
        implicantes, expresion = simplificar(3, minterminos)

        self.assertTrue(
            verificar_equivalencia(3, minterminos, implicantes)
        )
        self.assertEqual(expresion, "(C)")

    def test_funcion_constante_cero(self):
        implicantes, expresion = simplificar(3, [])

        self.assertEqual(implicantes, [])
        self.assertEqual(expresion, "0")
        self.assertTrue(verificar_equivalencia(3, [], implicantes))

    def test_funcion_constante_uno(self):
        minterminos = list(range(8))
        implicantes, expresion = simplificar(3, minterminos)

        self.assertEqual(expresion, "1")
        self.assertTrue(
            verificar_equivalencia(3, minterminos, implicantes)
        )

    def test_funcion_de_cuatro_variables(self):
        minterminos = [0, 2, 5, 7, 8, 10, 13, 15]
        implicantes, _ = simplificar(4, minterminos)

        self.assertTrue(
            verificar_equivalencia(4, minterminos, implicantes)
        )

    def test_mintermino_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            simplificar(3, [8])


if __name__ == "__main__":
    unittest.main()
