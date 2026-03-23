import time


# Esta función mide cuánto tarda en ejecutarse un algoritmo
def medir_tiempo(funcion, *args):
    inicio = time.perf_counter()
    resultado = funcion(*args)
    fin = time.perf_counter()
    return resultado, fin - inicio