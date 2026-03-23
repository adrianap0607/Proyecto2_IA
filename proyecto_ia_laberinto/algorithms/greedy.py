from models.nodo import Nodo
from structures.fronteras import PriorityQueue
from maze.maze_utils import expandir


def greedy(inicio, meta, laberinto, heuristica):
    frontera = PriorityQueue()
    raiz = Nodo(inicio, None, None, 0.0)
    frontera.ADD(raiz, priority=heuristica(inicio, meta))

    explorados = set()
    nodos_explorados = 0

    while not frontera.EMPTY():
        nodo = frontera.POP()
        nodos_explorados += 1

        if nodo.Estado == meta:
            explorados.add(nodo.Estado)
            return nodo, nodos_explorados, explorados

        if nodo.Estado in explorados:
            continue

        explorados.add(nodo.Estado)

        for hijo in expandir(nodo, laberinto):
            if hijo.Estado not in explorados:
                prioridad = heuristica(hijo.Estado, meta)
                frontera.ADD(hijo, priority=prioridad)

    return None, nodos_explorados, explorados