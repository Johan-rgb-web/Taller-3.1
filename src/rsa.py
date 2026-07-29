"""
Punto 2: RSA de juguete (Euclides extendido, llaves, cifrar y descifrar)
"""

import math

def euclides_extendido(a, b):
    if b == 0:
        return a, 1, 0
    gcd, x1, y1 = euclides_extendido(b, a % b)
    return gcd, y1, x1 - (a // b) * y1

def inverso_modular(a, m):
    gcd, x, _ = euclides_extendido(a, m)
    if gcd != 1:
        raise ValueError(f"No existe inverso para {a} mod {m}")
    return x % m

def generar_llaves(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)
    if math.gcd(e, phi) != 1:
        raise ValueError(f"e={e} no es coprimo con phi={phi}")
    d = inverso_modular(e, phi)
    return n, phi, d

def cifrar_rsa(m, e, n):
    return pow(m, e, n)

def descifrar_rsa(c, d, n):
    return pow(c, d, n)

if __name__ == "__main__":
    print("=== RSA DE JUGUETE ===")
    p, q, e = 61, 53, 17
    M = 65
    n, phi, d = generar_llaves(p, q, e)
    print(f"p={p}, q={q}, e={e}")
    print(f"n = {n}")
    print(f"φ(n) = {phi}")
    print(f"d = {d}")
    C = cifrar_rsa(M, e, n)
    M2 = descifrar_rsa(C, d, n)
    print(f"Mensaje original: {M}")
    print(f"Cifrado: {C}")
    print(f"Descifrado: {M2}")
    assert M2 == M, "Error en RSA"
    print("Prueba exitosa.")