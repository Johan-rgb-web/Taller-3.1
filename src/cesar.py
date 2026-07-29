"""
Punto 1: Cifrado César (cifrar, descifrar y fuerza bruta)
"""

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def cifrar(texto, k):
    texto = texto.upper()
    resultado = []
    for c in texto:
        if c in ALFABETO:
            idx = ALFABETO.index(c)
            resultado.append(ALFABETO[(idx + k) % 26])
        else:
            resultado.append(c)
    return "".join(resultado)

def descifrar(texto, k):
    texto = texto.upper()
    resultado = []
    for c in texto:
        if c in ALFABETO:
            idx = ALFABETO.index(c)
            resultado.append(ALFABETO[(idx - k) % 26])
        else:
            resultado.append(c)
    return "".join(resultado)

def fuerza_bruta(texto):
    for k in range(26):
        print(f"k = {k:2d} -> {descifrar(texto, k)}")

if __name__ == "__main__":
    print("=== CIFRADO CÉSAR ===")
    msg = "HOLA UNAL"
    k = 3
    cif = cifrar(msg, k)
    des = descifrar(cif, k)
    print(f"Original: {msg}")
    print(f"Cifrado (k=3): {cif}")
    print(f"Descifrado: {des}")
    print("\n--- Fuerza bruta sobre 'KROD XQDO' ---")
    fuerza_bruta("KROD XQDO")