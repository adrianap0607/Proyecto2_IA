def exportar_resultados(path_salida, resultados):
    with open(path_salida, "w", encoding="utf-8") as archivo:
        archivo.write("===== RESULTADOS DE LABERINTOS =====\n\n")

        for i, resultado in enumerate(resultados, start=1):
            archivo.write(f"Resultado #{i}\n")
            archivo.write(f"Laberinto: {resultado['laberinto']}\n")
            archivo.write(f"Algoritmo: {resultado['algoritmo']}\n")
            archivo.write(f"Longitud del camino: {resultado['longitud_camino']}\n")
            archivo.write(f"Nodos explorados: {resultado['nodos_explorados']}\n")
            archivo.write(f"Tiempo de ejecución: {resultado['tiempo']:.6f} segundos\n")
            archivo.write(f"Camino: {resultado['camino']}\n")
            archivo.write("\n")