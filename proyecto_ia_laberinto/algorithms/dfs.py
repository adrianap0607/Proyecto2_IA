from models.nodo import Nodo
from structures.fronteras import LIFOStack
from maze.maze_utils import expandir


def dfs(inicio, meta, laberinto):
    frontera = LIFOStack()
    raiz = Nodo(inicio, None, None, 0.0)
    frontera.ADD(raiz)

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

        for hijo in reversed(expandir(nodo, laberinto)):
            if hijo.Estado not in explorados:
                frontera.ADD(hijo)

    return None, nodos_explorados, explorados