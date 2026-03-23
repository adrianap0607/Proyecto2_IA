import random



# Esta función genera un laberinto aleatorio con paredes y caminos libres
def generar_laberinto_aleatorio(filas=20, columnas=20):
    # Aquí se va guardando la matriz del laberinto
    laberinto = []

    for i in range(filas):
        fila = []
        for j in range(columnas):
 # Aquí se decide si la celda será pared o camino
            if random.random() < 0.30:
                fila.append("1")
            else:
                fila.append("0")
        laberinto.append(fila)

    # Se coloca el inicio y la salida en posiciones fijas
    laberinto[0][0] = "2"
    laberinto[filas - 1][columnas - 1] = "3"

    return laberinto