from maze.maze_loader import cargar_laberinto
from maze.maze_generator import generar_laberinto_aleatorio
from maze.maze_utils import obtener_inicio, obtener_salida, validar_laberinto
from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.greedy import greedy
from algorithms.astar import a_star
from utils.heuristics import distancia_manhattan, distancia_euclidiana
from utils.metrics import medir_tiempo
from utils.exporter import exportar_resultados
from utils.menu import mostrar_menu_laberinto, mostrar_menu_algoritmos
from utils.matrix_printer import imprimir_laberinto_marcado

# Esta función arma el camino final desde el nodo meta
def convertir_camino(nodo_meta):
    # Si no hay solución, se regresa una lista vacía
    if nodo_meta is None:
        return []
    return nodo_meta.camino_estados()


# Aquí se controla todo el flujo principal del programa
def main():
    # Aquí se van guardando los resultados de cada ejecución
    resultados = []
    nombre_laberinto = None
    laberinto_actual = None

    # Este ciclo mantiene activo el menú principal
    while True:
        # Se muestra el menú para escoger el tipo de laberinto
        opcion_laberinto = mostrar_menu_laberinto()

        if opcion_laberinto == "0":
            print("Saliendo del programa...")
            break

        elif opcion_laberinto == "1":
            try:
                # Carga el laberinto base desde el archivo
                laberinto_actual = cargar_laberinto("test_maze.txt")
                nombre_laberinto = "test_maze.txt"
            except FileNotFoundError as e:
                print(e)
                continue

        elif opcion_laberinto == "2":
            # Genera un laberinto aleatorio
            laberinto_actual = generar_laberinto_aleatorio()
            nombre_laberinto = "Laberinto aleatorio"
            print("Laberinto aleatorio generado correctamente.")

        else:
            print("Opción inválida.")
            continue

        # Se valida que el laberinto tenga un formato correcto
        valido, mensaje = validar_laberinto(laberinto_actual)
        if not valido:
            print(mensaje)
            continue

        # Se obtiene el punto de inicio y la salida
        inicio = obtener_inicio(laberinto_actual)
        meta = obtener_salida(laberinto_actual)

        # Este ciclo mantiene activo el menú de algoritmos
        while True:
            # Se muestra el menú para escoger el algoritmo
            opcion_algoritmo = mostrar_menu_algoritmos()

            if opcion_algoritmo == "0":
                print("Saliendo del programa...")
                return

            elif opcion_algoritmo == "8":
                break

            elif opcion_algoritmo == "7":
                exportar_resultados("resultados.txt", resultados)
                print("Resultados exportados a resultados.txt")

            # Según la opción, se ejecuta el algoritmo elegido
            elif opcion_algoritmo == "1":
                (nodo_meta, nodos_explorados, explorados_set), tiempo = medir_tiempo(
                    bfs, inicio, meta, laberinto_actual
                )
                algoritmo = "BFS"

            elif opcion_algoritmo == "2":
                (nodo_meta, nodos_explorados, explorados_set), tiempo = medir_tiempo(
                    dfs, inicio, meta, laberinto_actual
                )
                algoritmo = "DFS"

            elif opcion_algoritmo == "3":
                (nodo_meta, nodos_explorados, explorados_set), tiempo = medir_tiempo(
                    greedy, inicio, meta, laberinto_actual, distancia_manhattan
                )
                algoritmo = "Greedy + Manhattan"

            elif opcion_algoritmo == "4":
                (nodo_meta, nodos_explorados, explorados_set), tiempo = medir_tiempo(
                    greedy, inicio, meta, laberinto_actual, distancia_euclidiana
                )
                algoritmo = "Greedy + Euclidiana"

            elif opcion_algoritmo == "5":
                (nodo_meta, nodos_explorados, explorados_set), tiempo = medir_tiempo(
                    a_star, inicio, meta, laberinto_actual, distancia_manhattan
                )
                algoritmo = "A* + Manhattan"

            elif opcion_algoritmo == "6":
                (nodo_meta, nodos_explorados, explorados_set), tiempo = medir_tiempo(
                    a_star, inicio, meta, laberinto_actual, distancia_euclidiana
                )
                algoritmo = "A* + Euclidiana"

            else:
                print("Opción inválida.")
                continue

            # Si se ejecutó un algoritmo, se imprimen y guardan los resultados
            if opcion_algoritmo in ["1", "2", "3", "4", "5", "6"]:
                # Se convierte el nodo meta en una lista con el camino completo
                camino = convertir_camino(nodo_meta)
                longitud_camino = len(camino)

                print(f"\n===== {algoritmo} =====")
                print(f"Laberinto usado: {nombre_laberinto}")

                if nodo_meta is None:
                    # Si no se encontró salida, igual se muestran las métricas
                    print("No se encontró solución.")
                    print("Longitud del camino: 0")
                    print("Nodos explorados:", nodos_explorados)
                    print(f"Tiempo de ejecución: {tiempo:.6f} segundos")
                    imprimir_laberinto_marcado(laberinto_actual, [], explorados_set)
                else:
                    # Si sí hay solución, se muestran los resultados del recorrido
                    print("Longitud del camino:", longitud_camino)
                    print("Nodos explorados:", nodos_explorados)
                    print(f"Tiempo de ejecución: {tiempo:.6f} segundos")
                    imprimir_laberinto_marcado(laberinto_actual, camino, explorados_set)

                # Se guarda este resultado para poder exportarlo después
                resultados.append({
                    "laberinto": nombre_laberinto,
                    "algoritmo": algoritmo,
                    "longitud_camino": longitud_camino,
                    "nodos_explorados": nodos_explorados,
                    "tiempo": tiempo,
                    "camino": camino
                })


if __name__ == "__main__":
    main()