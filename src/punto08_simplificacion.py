"""Punto 8: simplificación booleana mediante Quine-McCluskey."""

from itertools import product
from typing import Dict, Iterable, List, Optional, Set, Tuple

Implicante = Tuple[Optional[int], ...]


def validar_entrada(
    numero_variables: int,
    minterminos: Iterable[int],
) -> List[int]:
    if numero_variables not in (3, 4):
        raise ValueError("Solo se admiten funciones de 3 o 4 variables.")

    limite = 2 ** numero_variables
    lista = sorted(set(minterminos))

    if any(valor < 0 or valor >= limite for valor in lista):
        raise ValueError(
            f"Los minterminos deben estar entre 0 y {limite - 1}."
        )

    return lista


def entero_a_bits(valor: int, numero_variables: int) -> Implicante:
    return tuple(
        (valor >> posicion) & 1
        for posicion in reversed(range(numero_variables))
    )


def combinar(
    primero: Implicante,
    segundo: Implicante,
) -> Optional[Implicante]:
    """
    Combina dos implicantes si difieren exactamente en una posición
    cuyos valores son 0 y 1.
    """
    diferencias = 0
    resultado: List[Optional[int]] = []

    for bit_1, bit_2 in zip(primero, segundo):
        if bit_1 == bit_2:
            resultado.append(bit_1)
        elif bit_1 is None or bit_2 is None:
            return None
        else:
            diferencias += 1
            resultado.append(None)

    return tuple(resultado) if diferencias == 1 else None


def cubre(implicante: Implicante, mintermino: Implicante) -> bool:
    return all(
        bit_implicante is None or bit_implicante == bit_mintermino
        for bit_implicante, bit_mintermino in zip(
            implicante,
            mintermino,
        )
    )


def obtener_implicantes_primos(
    numero_variables: int,
    minterminos: Iterable[int],
) -> Set[Implicante]:
    actuales = {
        entero_a_bits(mintermino, numero_variables)
        for mintermino in minterminos
    }
    primos: Set[Implicante] = set()

    while actuales:
        usados: Set[Implicante] = set()
        siguientes: Set[Implicante] = set()
        lista_actual = list(actuales)

        for indice, primero in enumerate(lista_actual):
            for segundo in lista_actual[indice + 1:]:
                combinado = combinar(primero, segundo)

                if combinado is not None:
                    usados.add(primero)
                    usados.add(segundo)
                    siguientes.add(combinado)

        primos.update(actuales - usados)

        if not siguientes:
            break

        actuales = siguientes

    return primos


def numero_literales(implicante: Implicante) -> int:
    return sum(bit is not None for bit in implicante)


def seleccionar_cobertura(
    numero_variables: int,
    minterminos: List[int],
    implicantes: Set[Implicante],
) -> List[Implicante]:
    """
    Selecciona una cobertura mínima.

    Como solo se manejan 3 o 4 variables, es viable probar subconjuntos
    de los implicantes primos restantes.
    """
    bits_minterminos = {
        mintermino: entero_a_bits(mintermino, numero_variables)
        for mintermino in minterminos
    }

    cobertura: Dict[Implicante, Set[int]] = {
        implicante: {
            mintermino
            for mintermino, bits in bits_minterminos.items()
            if cubre(implicante, bits)
        }
        for implicante in implicantes
    }

    elegidos: Set[Implicante] = set()

    for mintermino in minterminos:
        candidatos = [
            implicante
            for implicante, cubiertos in cobertura.items()
            if mintermino in cubiertos
        ]

        if len(candidatos) == 1:
            elegidos.add(candidatos[0])

    cubiertos = set().union(
        *(cobertura[implicante] for implicante in elegidos),
        set(),
    )
    pendientes = set(minterminos) - cubiertos

    if not pendientes:
        return sorted(elegidos, key=str)

    restantes = [
        implicante
        for implicante in implicantes
        if implicante not in elegidos
        and cobertura[implicante] & pendientes
    ]

    mejor: Optional[Tuple[Implicante, ...]] = None
    mejor_costo: Optional[Tuple[int, int]] = None

    for cantidad in range(1, len(restantes) + 1):
        for subconjunto in product([False, True], repeat=len(restantes)):
            seleccionados = tuple(
                restantes[indice]
                for indice, usar in enumerate(subconjunto)
                if usar
            )

            if len(seleccionados) != cantidad:
                continue

            cobertura_total = set().union(
                *(cobertura[implicante] for implicante in seleccionados),
                set(),
            )

            if not pendientes.issubset(cobertura_total):
                continue

            costo = (
                len(seleccionados),
                sum(numero_literales(i) for i in seleccionados),
            )

            if mejor_costo is None or costo < mejor_costo:
                mejor = seleccionados
                mejor_costo = costo

        if mejor is not None:
            break

    if mejor is None:
        raise RuntimeError("No fue posible cubrir todos los minterminos.")

    return sorted(elegidos | set(mejor), key=str)


def implicante_a_texto(
    implicante: Implicante,
    variables: List[str],
) -> str:
    literales: List[str] = []

    for variable, bit in zip(variables, implicante):
        if bit == 1:
            literales.append(variable)
        elif bit == 0:
            literales.append(f"NOT {variable}")

    return " AND ".join(literales) if literales else "1"


def simplificar(
    numero_variables: int,
    minterminos: Iterable[int],
) -> Tuple[List[Implicante], str]:
    lista = validar_entrada(numero_variables, minterminos)
    variables = ["A", "B", "C", "D"][:numero_variables]

    if not lista:
        return [], "0"

    if len(lista) == 2 ** numero_variables:
        implicante = tuple([None] * numero_variables)
        return [implicante], "1"

    primos = obtener_implicantes_primos(numero_variables, lista)
    elegidos = seleccionar_cobertura(
        numero_variables,
        lista,
        primos,
    )
    expresion = " OR ".join(
        f"({implicante_a_texto(implicante, variables)})"
        for implicante in elegidos
    )

    return elegidos, expresion


def evaluar_implicantes(
    implicantes: Iterable[Implicante],
    valores: Tuple[int, ...],
) -> bool:
    return any(
        cubre(implicante, tuple(valores))
        for implicante in implicantes
    )


def verificar_equivalencia(
    numero_variables: int,
    minterminos: Iterable[int],
    implicantes: Iterable[Implicante],
) -> bool:
    conjunto_minterminos = set(minterminos)

    for valores in product([0, 1], repeat=numero_variables):
        indice = 0
        for bit in valores:
            indice = indice * 2 + bit

        original = indice in conjunto_minterminos
        simplificada = evaluar_implicantes(implicantes, valores)

        if original != simplificada:
            return False

    return True


def ejecutar_caso(
    numero_variables: int,
    minterminos: List[int],
) -> None:
    implicantes, expresion = simplificar(
        numero_variables,
        minterminos,
    )

    print(f"Variables: {numero_variables}")
    print(f"Minterminos: {minterminos}")
    print(f"Expresión simplificada: {expresion}")
    print(
        "Equivalencia verificada:",
        verificar_equivalencia(
            numero_variables,
            minterminos,
            implicantes,
        ),
    )
    print()


def ejecutar_demo() -> None:
    ejecutar_caso(3, [1, 3, 5, 7])
    ejecutar_caso(3, [0, 2, 5, 7])
    ejecutar_caso(4, [0, 2, 5, 7, 8, 10, 13, 15])


if __name__ == "__main__":
    ejecutar_demo()
