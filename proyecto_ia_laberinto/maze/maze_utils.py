from models.nodo import Nodo



# Esta función busca en qué posiciones aparece un valor dentro del laberinto
def buscar_valor(laberinto, valor):
    posiciones = []

    for i in range(len(laberinto)):
        for j in range(len(laberinto[0])):
            if laberinto[i][j] == valor:
                posiciones.append((i, j))

    return posiciones


def obtener_inicio(laberinto):
    inicios = buscar_valor(laberinto, "2")
    return inicios[0] if inicios else None


def obtener_salida(laberinto):
    salidas = buscar_valor(laberinto, "3")
    return salidas[0] if salidas else None


def posicion_valida(laberinto, posicion):
    fila, columna = posicion
    return 0 <= fila < len(laberinto) and 0 <= columna < len(laberinto[0])


def es_transitable(laberinto, posicion):
    fila, columna = posicion
    return laberinto[fila][columna] in ["0", "2", "3"]




def validar_laberinto(laberinto):
    if not laberinto:
        return False, "El laberinto está vacío."

    columnas = len(laberinto[0])

    for fila in laberinto:
        if len(fila) != columnas:
            return False, "Todas las filas deben tener el mismo tamaño."

        for celda in fila:
            if celda not in ["0", "1", "2", "3"]:
                return False, "El laberinto contiene caracteres inválidos."

    if obtener_inicio(laberinto) is None:
        return False, "El laberinto no tiene punto de inicio."

    if obtener_salida(laberinto) is None:
        return False, "El laberinto no tiene punto de salida."

    return True, "Laberinto válido."


def expandir(nodo: Nodo, laberinto):
    fila, columna = nodo.Estado

    movimientos = [
        ("Arriba", (fila - 1, columna)),
        ("Derecha", (fila, columna + 1)),
        ("Abajo", (fila + 1, columna)),
        ("Izquierda", (fila, columna - 1))
    ]

    hijos = []

    for accion, nueva_posicion in movimientos:
        if posicion_valida(laberinto, nueva_posicion) and es_transitable(laberinto, nueva_posicion):
            hijo = Nodo(
                Estado=nueva_posicion,
                Padre=nodo,
                Accion=accion,
                CostoCamino=nodo.CostoCamino + 1
            )
            hijos.append(hijo)

    return hijos