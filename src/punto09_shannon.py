"""Punto 9: frecuencias, probabilidades y entropía de Shannon."""

from collections import Counter
from math import log2
from typing import Dict


def frecuencias(texto: str) -> Dict[str, int]:
    """Cuenta cuántas veces aparece cada símbolo."""
    return dict(Counter(texto))


def probabilidades(texto: str) -> Dict[str, float]:
    """Calcula la probabilidad empírica de cada símbolo."""
    if not texto:
        return {}

    total = len(texto)
    return {
        simbolo: cantidad / total
        for simbolo, cantidad in frecuencias(texto).items()
    }


def entropia_shannon(texto: str) -> float:
    """Calcula la entropía de Shannon en bits por símbolo."""
    return -sum(
        probabilidad * log2(probabilidad)
        for probabilidad in probabilidades(texto).values()
    )


def simbolo_visible(simbolo: str) -> str:
    equivalencias = {
        " ": "[espacio]",
        "\n": "[salto de línea]",
        "\t": "[tabulación]",
    }
    return equivalencias.get(simbolo, simbolo)


def analizar_texto(texto: str) -> Dict[str, object]:
    return {
        "longitud": len(texto),
        "frecuencias": frecuencias(texto),
        "probabilidades": probabilidades(texto),
        "entropia": entropia_shannon(texto),
    }


def imprimir_analisis(nombre: str, texto: str) -> None:
    analisis = analizar_texto(texto)
    conteos = analisis["frecuencias"]
    probabilidades_texto = analisis["probabilidades"]

    print(f"\n{nombre}")
    print(f"Texto: {texto!r}")
    print(f"Longitud: {analisis['longitud']}")
    print("+------------------+------------+--------------+")
    print("| Símbolo          | Frecuencia | Probabilidad |")
    print("+------------------+------------+--------------+")

    for simbolo in sorted(conteos):
        visible = simbolo_visible(simbolo)
        frecuencia = conteos[simbolo]
        probabilidad = probabilidades_texto[simbolo]

        print(
            f"| {visible:<16} | {frecuencia:^10} | "
            f"{probabilidad:^12.6f} |"
        )

    print("+------------------+------------+--------------+")
    print(
        f"Entropía: {analisis['entropia']:.6f} bits/símbolo"
    )


def comparar_textos(texto_1: str, texto_2: str) -> str:
    entropia_1 = entropia_shannon(texto_1)
    entropia_2 = entropia_shannon(texto_2)

    if abs(entropia_1 - entropia_2) < 1e-12:
        return "Los dos textos tienen la misma entropía."

    if entropia_1 > entropia_2:
        return (
            "El primer texto tiene mayor entropía porque su distribución "
            "de símbolos produce más incertidumbre."
        )

    return (
        "El segundo texto tiene mayor entropía porque su distribución "
        "de símbolos produce más incertidumbre."
    )


def ejecutar_demo() -> None:
    repetitivo = "AAAAAAAAAAAAAAAA"
    variado = "ABCDEFGH12345678"

    imprimir_analisis("MENSAJE REPETITIVO", repetitivo)
    imprimir_analisis("MENSAJE VARIADO", variado)

    print("\nCOMPARACIÓN")
    print(comparar_textos(repetitivo, variado))


if __name__ == "__main__":
    ejecutar_demo()
