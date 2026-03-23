from models.nodo import Nodo
from structures.fronteras import FIFOQueue
from maze.maze_utils import expandir


def bfs(inicio, meta, laberinto):
    frontera = FIFOQueue()
    raiz = Nodo(inicio, None, None, 0.0)
    frontera.ADD(raiz)

    explorados = set([inicio])
    nodos_explorados = 0

    while not frontera.EMPTY():
        nodo = frontera.POP()
        nodos_explorados += 1

        if nodo.Estado == meta:
            return nodo, nodos_explorados, explorados

        for hijo in expandir(nodo, laberinto):
            if hijo.Estado not in explorados:
                explorados.add(hijo.Estado)
                frontera.ADD(hijo)

    return None, nodos_explorados, explorados