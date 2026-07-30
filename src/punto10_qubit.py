"""Punto 10: simulador elemental de un qubit."""

import math
import random
from typing import Dict, List, Optional, Tuple

Complejo = complex
Vector = Tuple[Complejo, Complejo]
Matriz = Tuple[Tuple[Complejo, Complejo], Tuple[Complejo, Complejo]]

X: Matriz = (
    (0, 1),
    (1, 0),
)

Z: Matriz = (
    (1, 0),
    (0, -1),
)

H: Matriz = (
    (1 / math.sqrt(2), 1 / math.sqrt(2)),
    (1 / math.sqrt(2), -1 / math.sqrt(2)),
)


def norma_cuadrada(valor: Complejo) -> float:
    return abs(valor) ** 2


def estado_normalizado(
    estado: Vector,
    tolerancia: float = 1e-10,
) -> bool:
    norma = norma_cuadrada(estado[0]) + norma_cuadrada(estado[1])
    return math.isclose(norma, 1.0, abs_tol=tolerancia)


def aplicar_compuerta(compuerta: Matriz, estado: Vector) -> Vector:
    """Multiplica una matriz 2x2 por el vector de estado."""
    if not estado_normalizado(estado):
        raise ValueError("El estado de entrada debe estar normalizado.")

    alfa, beta = estado

    resultado = (
        compuerta[0][0] * alfa + compuerta[0][1] * beta,
        compuerta[1][0] * alfa + compuerta[1][1] * beta,
    )

    if not estado_normalizado(resultado):
        raise ValueError("La compuerta no conservó la normalización.")

    return resultado


def aplicar_secuencia(
    estado: Vector,
    compuertas: List[Matriz],
) -> Vector:
    """Aplica las compuertas en el orden recibido."""
    resultado = estado

    for compuerta in compuertas:
        resultado = aplicar_compuerta(compuerta, resultado)

    return resultado


def probabilidades_medicion(estado: Vector) -> Dict[int, float]:
    """Obtiene las probabilidades teóricas de medir 0 o 1."""
    if not estado_normalizado(estado):
        raise ValueError("El estado debe estar normalizado.")

    probabilidad_0 = norma_cuadrada(estado[0])
    probabilidad_1 = norma_cuadrada(estado[1])
    total = probabilidad_0 + probabilidad_1

    return {
        0: probabilidad_0 / total,
        1: probabilidad_1 / total,
    }


def simular_mediciones(
    estado: Vector,
    repeticiones: int = 1000,
    semilla: Optional[int] = None,
) -> Dict[int, int]:
    """
    Simula mediciones independientes.

    Cada repetición empieza con el mismo estado preparado. Esto evita
    reutilizar el estado colapsado de una medición anterior.
    """
    if repeticiones <= 0:
        raise ValueError("El número de mediciones debe ser positivo.")

    probabilidades = probabilidades_medicion(estado)
    generador = random.Random(semilla)
    conteos = {0: 0, 1: 0}

    for _ in range(repeticiones):
        aleatorio = generador.random()
        resultado = 0 if aleatorio < probabilidades[0] else 1
        conteos[resultado] += 1

    return conteos


def estados_aproximadamente_iguales(
    primero: Vector,
    segundo: Vector,
    tolerancia: float = 1e-10,
) -> bool:
    """Compara dos vectores componente a componente con una tolerancia."""
    return all(
        math.isclose(a.real, b.real, abs_tol=tolerancia)
        and math.isclose(a.imag, b.imag, abs_tol=tolerancia)
        for a, b in zip(primero, segundo)
    )


def medir(
    estado: Vector,
    semilla: Optional[int] = None,
) -> int:
    """Realiza una medición individual del qubit y devuelve 0 o 1."""
    probabilidades = probabilidades_medicion(estado)
    generador = random.Random(semilla)
    return 0 if generador.random() < probabilidades[0] else 1