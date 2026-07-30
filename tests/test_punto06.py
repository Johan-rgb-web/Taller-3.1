import unittest

from src.punto06_coloreo import (
    coloracion_valida,
    colorear_grafo,
    crear_grafo,
    grafo_ejemplo,
)


class TestColoreo(unittest.TestCase):
    def test_grafo_ejemplo(self):
        grafo = grafo_ejemplo()
        colores = colorear_grafo(grafo)

        self.assertEqual(len(grafo), 10)
        self.assertTrue(coloracion_valida(grafo, colores))

    def test_triangulo_necesita_tres_colores(self):
        grafo = crear_grafo(
            ["A", "B", "C"],
            [("A", "B"), ("B", "C"), ("C", "A")],
        )
        colores = colorear_grafo(grafo)

        self.assertTrue(coloracion_valida(grafo, colores))
        self.assertEqual(len(set(colores.values())), 3)

    def test_grafo_sin_aristas_usa_un_color(self):
        grafo = crear_grafo(["A", "B", "C"], [])
        colores = colorear_grafo(grafo)

        self.assertTrue(coloracion_valida(grafo, colores))
        self.assertEqual(len(set(colores.values())), 1)

    def test_coloracion_invalida(self):
        grafo = crear_grafo(["A", "B"], [("A", "B")])
        colores = {"A": 1, "B": 1}

        self.assertFalse(coloracion_valida(grafo, colores))


if __name__ == "__main__":
    unittest.main()
