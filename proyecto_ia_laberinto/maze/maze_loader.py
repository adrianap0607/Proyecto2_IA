import os


def cargar_laberinto(path_txt: str):
    if not os.path.exists(path_txt):
        raise FileNotFoundError(f"No se encontró el archivo: {path_txt}")

    laberinto = []

    with open(path_txt, "r", encoding="utf-8") as archivo:
        for linea in archivo:
            fila = list(linea.strip())
            if fila:
                laberinto.append(fila)

    return laberinto