import math
import os
import sys

RUTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if RUTA_RAIZ not in sys.path:
    sys.path.insert(0, RUTA_RAIZ)

from estructuras.min_heap import MinHeap


def _obtener_nodos(grafo):
    if hasattr(grafo, "obtener_nodos"):
        return list(grafo.obtener_nodos())
    if hasattr(grafo, "nodos"):
        return list(grafo.nodos.keys()) if isinstance(grafo.nodos, dict) else list(grafo.nodos)
    if hasattr(grafo, "vertices"):
        return list(grafo.vertices.keys()) if isinstance(grafo.vertices, dict) else list(grafo.vertices)
    if hasattr(grafo, "adyacencia"):
        return list(grafo.adyacencia.keys())
    return []


def _obtener_coords(grafo, nodo_id):
    if hasattr(grafo, "coordenadas") and isinstance(grafo.coordenadas, dict) and nodo_id in grafo.coordenadas:
        c = grafo.coordenadas[nodo_id]
        if isinstance(c, dict):
            return (c.get("x", 0), c.get("y", 0))
        return (c[0], c[1])
    if hasattr(grafo, "obtener_coordenadas"):
        return grafo.obtener_coordenadas(nodo_id)
    if hasattr(grafo, "nodos") and isinstance(grafo.nodos, dict) and nodo_id in grafo.nodos:
        nodo = grafo.nodos[nodo_id]
        if isinstance(nodo, dict):
            return (nodo.get("x", 0), nodo.get("y", 0))
        if isinstance(nodo, (tuple, list)):
            return (nodo[0], nodo[1])
        return (getattr(nodo, "x", 0), getattr(nodo, "y", 0))
    return (0, 0)


def calcular_heuristica_euclidiana(*args):
    """Calcula la distancia euclidiana en línea recta entre dos estaciones."""
    if len(args) == 4:
        x1, y1, x2, y2 = args
        return math.hypot(x2 - x1, y2 - y1)
    if len(args) == 2:
        a, b = args
        if isinstance(a, (tuple, list)) and isinstance(b, (tuple, list)):
            return math.hypot(b[0] - a[0], b[1] - a[1])
        if isinstance(a, dict) and isinstance(b, dict):
            return math.hypot(b.get("x", 0) - a.get("x", 0), b.get("y", 0) - a.get("y", 0))
        return math.hypot(getattr(b, "x", 0) - getattr(a, "x", 0), getattr(b, "y", 0) - getattr(a, "y", 0))
    if len(args) == 3:
        grafo, origen, destino = args
        x1, y1 = _obtener_coords(grafo, origen)
        x2, y2 = _obtener_coords(grafo, destino)
        return math.hypot(x2 - x1, y2 - y1)
    return 0


def _reconstruir_ruta(predecesores, destino):
    ruta = []
    actual = destino
    while actual is not None:
        ruta.append(actual)
        actual = predecesores.get(actual)
    ruta.reverse()
    return ruta


def buscar_a_estrella(grafo, origen, destino, heuristica=None, coordenadas=None, **kwargs):
    """
    Algoritmo A* usando MinHeap propio (insertar(prioridad, elemento)).
    Permite actualizar y reabrir nodos si se encuentra un camino de menor costo g(n).
    """
    if origen == destino:
        return [origen], 0, 1

    nodos = _obtener_nodos(grafo)
    g_score = {n: float("inf") for n in nodos}
    g_score[origen] = 0

    def estimar_h(nodo_id):
        if callable(heuristica):
            try:
                return heuristica(nodo_id, destino)
            except TypeError:
                return heuristica(nodo_id)
        if isinstance(heuristica, dict):
            return heuristica.get(nodo_id, 0)
        if isinstance(coordenadas, dict) and nodo_id in coordenadas and destino in coordenadas:
            return calcular_heuristica_euclidiana(coordenadas[nodo_id], coordenadas[destino])
        return calcular_heuristica_euclidiana(grafo, nodo_id, destino)

    predecesores = {origen: None}
    heap = MinHeap()
    heap.insertar(estimar_h(origen), (0, origen))

    explorados = 0

    while not heap.esta_vacia():
        extraido = heap.extraer_min()
        if isinstance(extraido, tuple) and len(extraido) == 2 and isinstance(extraido[1], tuple):
            _, (g_actual, actual) = extraido
        else:
            g_actual, actual = extraido

        if g_actual > g_score.get(actual, float("inf")):
            continue

        explorados += 1

        if actual == destino:
            ruta = _reconstruir_ruta(predecesores, destino)
            return ruta, int(round(g_actual)), explorados

        for arista in grafo.obtener_vecinos(actual):
            vecino = arista.destino
            tentativo_g = g_actual + arista.peso

            if tentativo_g < g_score.get(vecino, float("inf")):
                g_score[vecino] = tentativo_g
                predecesores[vecino] = actual
                f_vecino = tentativo_g + estimar_h(vecino)
                heap.insertar(f_vecino, (tentativo_g, vecino))

    return [], float("inf"), explorados