def imprimir_laberinto_marcado(laberinto, camino=None, explorados=None):
    if camino is None:
        camino = []

    if explorados is None:
        explorados = set()

    copia = [fila[:] for fila in laberinto]

    for fila, columna in explorados:
        if copia[fila][columna] == "0":
            copia[fila][columna] = "X"

    for fila, columna in camino:
        if copia[fila][columna] in ["0", "X"]:
            copia[fila][columna] = "Y"

    print("\n===== LABERINTO MARCADO =====")
    for fila in copia:
        print(" ".join(fila))