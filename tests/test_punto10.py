import math
import unittest

from punto10_qubit import (
    H,
    X,
    Z,
    aplicar_compuerta,
    aplicar_secuencia,
    estado_normalizado,
    estados_aproximadamente_iguales,
    medir,
    probabilidades_medicion,
    simular_mediciones,
)


class TestPunto10(unittest.TestCase):

    def test_estados_basicos_normalizados(self):
        self.assertTrue(estado_normalizado((1 + 0j, 0 + 0j)))
        self.assertTrue(estado_normalizado((0 + 0j, 1 + 0j)))
        self.assertFalse(estado_normalizado((1 + 0j, 1 + 0j)))

    def test_aplicar_x_a_cero_da_uno(self):
        resultado = aplicar_compuerta(X, (1 + 0j, 0 + 0j))
        esperado = (0 + 0j, 1 + 0j)

        self.assertTrue(
            estados_aproximadamente_iguales(resultado, esperado)
        )

    def test_aplicar_x_a_uno_da_cero(self):
        resultado = aplicar_compuerta(X, (0 + 0j, 1 + 0j))
        esperado = (1 + 0j, 0 + 0j)

        self.assertTrue(
            estados_aproximadamente_iguales(resultado, esperado)
        )

    def test_z_a_cero(self):
        resultado = aplicar_compuerta(Z, (1 + 0j, 0 + 0j))

        self.assertTrue(
            estados_aproximadamente_iguales(
                resultado,
                (1 + 0j, 0 + 0j),
            )
        )

    def test_z_a_uno_cambia_la_fase(self):
        resultado = aplicar_compuerta(Z, (0 + 0j, 1 + 0j))

        self.assertTrue(
            estados_aproximadamente_iguales(
                resultado,
                (0 + 0j, -1 + 0j),
            )
        )

    def test_h_a_cero_crea_superposicion(self):
        resultado = aplicar_compuerta(H, (1 + 0j, 0 + 0j))
        a = 1 / math.sqrt(2)
        esperado = (a, a)

        self.assertTrue(
            estados_aproximadamente_iguales(resultado, esperado)
        )

    def test_h_dos_veces_devuelve_cero(self):
        resultado = aplicar_secuencia(
            (1 + 0j, 0 + 0j),
            [H, H],
        )

        self.assertTrue(
            estados_aproximadamente_iguales(
                resultado,
                (1 + 0j, 0 + 0j),
            )
        )

    def test_probabilidades_estado_cero(self):
        probabilidades = probabilidades_medicion((1 + 0j, 0 + 0j))

        self.assertAlmostEqual(probabilidades[0], 1.0)
        self.assertAlmostEqual(probabilidades[1], 0.0)

    def test_probabilidades_estado_uno(self):
        probabilidades = probabilidades_medicion((0 + 0j, 1 + 0j))

        self.assertAlmostEqual(probabilidades[0], 0.0)
        self.assertAlmostEqual(probabilidades[1], 1.0)

    def test_probabilidades_superposicion(self):
        a = 1 / math.sqrt(2)
        probabilidades = probabilidades_medicion((a, a))

        self.assertAlmostEqual(probabilidades[0], 0.5)
        self.assertAlmostEqual(probabilidades[1], 0.5)

    def test_simulaciones_suman_repeticiones(self):
        a = 1 / math.sqrt(2)
        conteos = simular_mediciones(
            (a, a),
            repeticiones=1000,
            semilla=42,
        )

        self.assertEqual(conteos[0] + conteos[1], 1000)

    def test_simulacion_estado_cero(self):
        conteos = simular_mediciones(
            (1 + 0j, 0 + 0j),
            repeticiones=100,
            semilla=42,
        )

        self.assertEqual(conteos[0], 100)
        self.assertEqual(conteos[1], 0)

    def test_medir_estado_cero(self):
        for semilla in range(10):
            self.assertEqual(
                medir((1 + 0j, 0 + 0j), semilla=semilla),
                0,
            )

    def test_estado_no_normalizado_lanza_error(self):
        with self.assertRaises(ValueError):
            aplicar_compuerta(X, (1 + 0j, 1 + 0j))

        with self.assertRaises(ValueError):
            probabilidades_medicion((1 + 0j, 1 + 0j))

    def test_repeticiones_invalidas(self):
        with self.assertRaises(ValueError):
            simular_mediciones(
                (1 + 0j, 0 + 0j),
                repeticiones=0,
            )


if __name__ == "__main__":
    unittest.main()