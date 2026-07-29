"""
Punto 3: MPC - Promedio secreto con 3 servidores
"""

import random

def dividir_nota(x, M):
    s1 = random.randint(0, M-1)
    s2 = random.randint(0, M-1)
    s3 = (x - s1 - s2) % M
    return s1, s2, s3

def protocolo_promedio(notas, M=1000003):
    total_s1 = total_s2 = total_s3 = 0
    for x in notas:
        s1, s2, s3 = dividir_nota(x, M)
        total_s1 = (total_s1 + s1) % M
        total_s2 = (total_s2 + s2) % M
        total_s3 = (total_s3 + s3) % M
    suma = (total_s1 + total_s2 + total_s3) % M
    return suma, suma / len(notas)

if __name__ == "__main__":
    print("=== MPC - PROMEDIO SECRETO ===")
    notas = [40, 35, 50, 25]
    suma, prom = protocolo_promedio(notas)
    print(f"Notas: {notas}")
    print(f"Suma reconstruida: {suma} (esperada 150)")
    print(f"Promedio: {prom} (esperado 37.5)")
    assert suma == 150
    assert prom == 37.5

    notas2 = [10, 20, 30, 40, 50]
    suma2, prom2 = protocolo_promedio(notas2)
    print(f"\nNotas: {notas2}")
    print(f"Suma: {suma2} (esperada 150)")
    print(f"Promedio: {prom2} (esperado 30.0)")
    assert suma2 == 150