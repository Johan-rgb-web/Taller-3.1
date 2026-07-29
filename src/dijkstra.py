"""
Punto 4: Ruta más corta con Dijkstra (pesos no negativos)
"""

import heapq
import math

def dijkstra(grafo, origen, destino):
    dist = {v: math.inf for v in grafo}
    prev = {v: None for v in grafo}
    dist[origen] = 0
    heap = [(0, origen)]

    while heap:
        d_actual, u = heapq.heappop(heap)
        if d_actual > dist[u]:
            continue
        if u == destino:
            break
        for v, peso in grafo.get(u, []):
            nueva = d_actual + peso
            if nueva < dist[v]:
                dist[v] = nueva
                prev[v] = u
                heapq.heappush(heap, (nueva, v))

    if dist[destino] == math.inf:
        return math.inf, []

    ruta = []
    actual = destino
    while actual is not None:
        ruta.append(actual)
        actual = prev[actual]
    ruta.reverse()
    return dist[destino], ruta

if __name__ == "__main__":
    print("=== DIJKSTRA - RUTA MÁS CORTA ===")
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

    dist, ruta = dijkstra(grafo, "Portal", "Biblioteca")
    print(f"Portal -> Biblioteca: Distancia {dist}, Ruta: {' -> '.join(ruta)}")