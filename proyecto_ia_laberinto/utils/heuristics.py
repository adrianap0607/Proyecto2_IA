import math


def distancia_manhattan(actual, meta):
    x1, y1 = actual
    x2, y2 = meta
    return abs(x1 - x2) + abs(y1 - y2)


def distancia_euclidiana(actual, meta):
    x1, y1 = actual
    x2, y2 = meta
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)