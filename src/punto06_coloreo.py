"""Punto 6: coloreo voraz de un grafo de conflictos."""

from collections import defaultdict
from typing import Dict, Iterable, List, Set, Tuple

Grafo = Dict[str, Set[str]]
Coloracion = Dict[str, int]


def crear_grafo(
    vertices: Iterable[str],
    aristas: Iterable[Tuple[str, str]],
) -> Grafo:
    """Construye un grafo no dirigido a partir de sus vértices y aristas."""
    grafo: Grafo = {vertice: set() for vertice in vertices}

    for origen, destino in aristas:
        if origen == destino:
            raise ValueError("El grafo de conflictos no admite lazos.")

        if origen not in grafo or destino not in grafo:
            raise ValueError(
                f"La arista ({origen}, {destino}) contiene un vértice desconocido."
            )

        grafo[origen].add(destino)
        grafo[destino].add(origen)

    return grafo


def colorear_grafo(grafo: Grafo) -> Coloracion:
    """
    Colorea el grafo mediante un algoritmo voraz.

    Los vértices se procesan en orden descendente de grado. Para cada uno,
    se asigna el menor color positivo que no aparezca en sus vecinos ya
    coloreados.
    """
    orden = sorted(grafo, key=lambda vertice: (-len(grafo[vertice]), vertice))
    colores: Coloracion = {}

    for vertice in orden:
        colores_vecinos = {
            colores[vecino]
            for vecino in grafo[vertice]
            if vecino in colores
        }

        color = 1
        while color in colores_vecinos:
            color += 1

        colores[vertice] = color

    return colores


def coloracion_valida(grafo: Grafo, colores: Coloracion) -> bool:
    """Verifica que todos los vértices estén coloreados sin conflictos."""
    if set(grafo) != set(colores):
        return False

    for vertice, vecinos in grafo.items():
        for vecino in vecinos:
            if colores[vertice] == colores[vecino]:
                return False

    return True


def agrupar_por_color(colores: Coloracion) -> Dict[int, List[str]]:
    """Agrupa los cursos que pueden presentar examen en la misma franja."""
    grupos: Dict[int, List[str]] = defaultdict(list)

    for vertice, color in colores.items():
        grupos[color].append(vertice)

    return {
        color: sorted(vertices)
        for color, vertices in sorted(grupos.items())
    }


def grafo_ejemplo() -> Grafo:
    """Retorna un grafo de conflictos con 10 cursos."""
    cursos = [
        "Calculo",
        "Algebra",
        "Programacion",
        "Discretas",
        "Fisica",
        "Estadistica",
        "BasesDatos",
        "Redes",
        "Logica",
        "Arquitectura",
    ]

    conflictos = [
        ("Calculo", "Algebra"),
        ("Calculo", "Fisica"),
        ("Calculo", "Estadistica"),
        ("Algebra", "Programacion"),
        ("Algebra", "Discretas"),
        ("Algebra", "Fisica"),
        ("Programacion", "Discretas"),
        ("Programacion", "BasesDatos"),
        ("Programacion", "Redes"),
        ("Programacion", "Arquitectura"),
        ("Discretas", "Logica"),
        ("Discretas", "BasesDatos"),
        ("Fisica", "Estadistica"),
        ("BasesDatos", "Redes"),
        ("Redes", "Arquitectura"),
        ("Logica", "Arquitectura"),
    ]

    return crear_grafo(cursos, conflictos)


def ejecutar_demo() -> None:
    grafo = grafo_ejemplo()
    colores = colorear_grafo(grafo)
    grupos = agrupar_por_color(colores)

    print("COLOREO DE EXÁMENES")
    print(f"Coloración válida: {coloracion_valida(grafo, colores)}")
    print(f"Número de franjas usadas: {len(grupos)}")

    for color, cursos in grupos.items():
        print(f"Franja {color}: {', '.join(cursos)}")


if __name__ == "__main__":
    ejecutar_demo()
