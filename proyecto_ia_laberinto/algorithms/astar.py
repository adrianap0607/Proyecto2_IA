from models.nodo import Nodo
from structures.fronteras import PriorityQueue
from maze.maze_utils import expandir


def a_star(inicio, meta, laberinto, heuristica):
    frontera = PriorityQueue()
    raiz = Nodo(inicio, None, None, 0.0)
    frontera.ADD(raiz, priority=heuristica(inicio, meta))

    mejor_costo = {inicio: 0.0}
    explorados = set()
    nodos_explorados = 0

    while not frontera.EMPTY():
        nodo = frontera.POP()
        nodos_explorados += 1
        explorados.add(nodo.Estado)

        if nodo.Estado == meta:
            return nodo, nodos_explorados, explorados

        if nodo.CostoCamino > mejor_costo.get(nodo.Estado, float("inf")):
            continue

        for hijo in expandir(nodo, laberinto):
            if hijo.CostoCamino < mejor_costo.get(hijo.Estado, float("inf")):
                mejor_costo[hijo.Estado] = hijo.CostoCamino
                prioridad = hijo.CostoCamino + heuristica(hijo.Estado, meta)
                frontera.ADD(hijo, priority=prioridad)

    return None, nodos_explorados, explorados