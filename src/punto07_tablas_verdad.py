"""Punto 7: tablas de verdad y evaluación de circuitos lógicos."""

from itertools import product
from typing import Callable, Dict, List, Tuple

Asignacion = Dict[str, bool]
Expresion = Callable[[bool, bool, bool, bool], bool]
FilaTabla = Tuple[bool, bool, bool, bool, bool]


def expresion_1(a: bool, b: bool, c: bool, d: bool) -> bool:
    """(A AND B) OR (NOT C)."""
    return (a and b) or (not c)


def expresion_2(a: bool, b: bool, c: bool, d: bool) -> bool:
    """(A XOR B) AND C."""
    return (a != b) and c


def expresion_3(a: bool, b: bool, c: bool, d: bool) -> bool:
    """(A OR B) AND ((NOT A) OR C)."""
    return (a or b) and ((not a) or c)


EXPRESIONES: Dict[str, Expresion] = {
    "(A AND B) OR (NOT C)": expresion_1,
    "(A XOR B) AND C": expresion_2,
    "(A OR B) AND ((NOT A) OR C)": expresion_3,
}


def evaluar_expresion(
    expresion: Expresion,
    valores: Asignacion,
) -> bool:
    """Evalúa una expresión para valores concretos de A, B, C y D."""
    faltantes = {"A", "B", "C", "D"} - set(valores)

    if faltantes:
        raise ValueError(
            f"Faltan valores para: {', '.join(sorted(faltantes))}"
        )

    return expresion(
        bool(valores["A"]),
        bool(valores["B"]),
        bool(valores["C"]),
        bool(valores["D"]),
    )


def generar_tabla(expresion: Expresion) -> List[FilaTabla]:
    """Genera las 16 combinaciones posibles de cuatro variables."""
    tabla: List[FilaTabla] = []

    for a, b, c, d in product([False, True], repeat=4):
        resultado = expresion(a, b, c, d)
        tabla.append((a, b, c, d, resultado))

    return tabla


def convertir_bit(valor: bool) -> int:
    return int(valor)


def imprimir_tabla(nombre: str, expresion: Expresion) -> None:
    print(f"\nExpresión: {nombre}")
    print("+---+---+---+---+-----------+")
    print("| A | B | C | D | Resultado |")
    print("+---+---+---+---+-----------+")

    for a, b, c, d, resultado in generar_tabla(expresion):
        print(
            f"| {convertir_bit(a)} | {convertir_bit(b)} | "
            f"{convertir_bit(c)} | {convertir_bit(d)} |"
            f"     {convertir_bit(resultado)}     |"
        )

    print("+---+---+---+---+-----------+")


def ejecutar_demo() -> None:
    for nombre, expresion in EXPRESIONES.items():
        imprimir_tabla(nombre, expresion)

    entrada = {"A": True, "B": False, "C": True, "D": False}
    resultado = evaluar_expresion(expresion_2, entrada)

    print("\nEvaluación concreta")
    print(f"Entrada: {entrada}")
    print(f"(A XOR B) AND C = {convertir_bit(resultado)}")


if __name__ == "__main__":
    ejecutar_demo()
