"""
Punto 5: Cierre de estación - mide el impacto en la red.
Contiene su propia copia de Dijkstra para que no dependa de otros archivos al ejecutarse.
"""

import heapq
import math

# --- Dijkstra copiado localmente para que este archivo sea 100% independiente ---
def _dijkstra(grafo, origen, destino):
    dist = {v: math.inf for v in grafo}
    prev = {v: None for v in grafo}
    dist[origen] = 0
    heap = [(0, origen)]
    while heap:
        d_act, u = heapq.heappop(heap)
        if d_act > dist[u]:
            continue
        if u == destino:
            break
        for v, peso in grafo.get(u, []):
            nd = d_act + peso
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    if dist[destino] == math.inf:
        return math.inf, []
    ruta = []
    act = destino
    while act is not None:
        ruta.append(act)
        act = prev[act]
    ruta.reverse()
    return dist[destino], ruta

def eliminar_vertice(grafo, vertice):
    nuevo = {v: [] for v in grafo if v != vertice}
    for v, vecinos in grafo.items():
        if v == vertice:
            continue
        for u, peso in vecinos:
            if u != vertice:
                nuevo[v].append((u, peso))
    return nuevo

def evaluar_impacto(grafo, pares, vertice_cerrado):
    # Antes
    antes = {}
    for o, d in pares:
        dist, _ = _dijkstra(grafo, o, d)
        antes[(o, d)] = dist

    # Después
    grafo_nuevo = eliminar_vertice(grafo, vertice_cerrado)
    despues = {}
    for o, d in pares:
        if o in grafo_nuevo and d in grafo_nuevo:
            dist, _ = _dijkstra(grafo_nuevo, o, d)
        else:
            dist = math.inf
        despues[(o, d)] = dist

    # Tabla
    print(f"\n--- IMPACTO POR CIERRE DE '{vertice_cerrado}' ---")
    print(f"{'Origen':<12} {'Destino':<12} {'Antes':<8} {'Después':<8} {'Diferencia':<12} {'Estado'}")
    print("-" * 70)
    for o, d in pares:
        a = antes[(o, d)]
        des = despues[(o, d)]
        if a == math.inf and des == math.inf:
            dif, estado = "N/A", "desconectado (ya antes)"
        elif des == math.inf:
            dif, estado = "N/A", "desconectado"
        else:
            dif = des - a if a != math.inf else "N/A"
            estado = "cambio" if dif != 0 else "sin cambio"
        a_str = "∞" if a == math.inf else str(a)
        des_str = "∞" if des == math.inf else str(des)
        print(f"{o:<12} {d:<12} {a_str:<8} {des_str:<8} {str(dif):<12} {estado}")

if __name__ == "__main__":
    print("=== PUNTO 5: CIERRE DE ESTACIÓN ===")
    grafo = {
        "Portal": [("Calle26", 5), ("Museo", 3)],
        "Calle26": [("Portal", 5), ("Universidad", 4), ("Centro", 2)],
        "Museo": [("Portal", 3), ("Centro", 6), ("Parque", 7)],
        "Universidad": [("Calle26", 4), ("Centro", 1), ("Estadio", 8)],
        "Centro": [("Calle26", 2), ("Museo", 6), ("Universidad", 1), ("Parque", 3)],
        "Parque": [("Museo", 7), ("Centro", 3), ("Estadio", 2)],
        "Estadio": [("Universidad", 8), ("Parque", 2), ("Biblioteca", 5)],
        "Biblioteca": [("Estadio", 5)]
    }
    pares = [
        ("Portal", "Biblioteca"),
        ("Calle26", "Parque"),
        ("Museo", "Estadio"),
        ("Universidad", "Biblioteca"),
        ("Centro", "Parque")
    ]
    evaluar_impacto(grafo, pares, "Centro")
    evaluar_impacto(grafo, pares, "Estadio")