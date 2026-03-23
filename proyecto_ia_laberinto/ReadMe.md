

# Maze Solver

Proyecto para resolver y comparar algoritmos de búsqueda en laberintos. Se implementaron algoritmos no informados e informados para analizar cómo cambia el resultado según la estrategia de búsqueda y la heurística usada.

## Algoritmos

### No informados

**BFS**  
Explora el laberinto por niveles. Usa una cola FIFO, por lo que revisa primero los nodos que entraron primero.

**DFS**  
Explora una rama hasta el fondo antes de regresar. Usa una pila LIFO, por eso trabaja con la lógica de último en entrar, primero en salir.

### Informados

**Greedy Best-First Search**  
Toma decisiones basándose solo en la heurística. Escoge el nodo que parece estar más cerca de la meta, sin considerar el costo acumulado.

**A\***  
Combina el costo recorrido con la heurística. Gracias a eso suele encontrar mejores resultados que Greedy y, con una heurística adecuada, puede encontrar el camino óptimo.

## Heurísticas

**Manhattan**  
Mide cuánto hace falta moverse en filas y columnas para llegar a la meta.

```text
|fila_actual - fila_meta| + |col_actual - col_meta|
```

**Euclidiana**  
Calcula la distancia en línea recta entre el nodo actual y la meta.

```text
sqrt((fila_actual - fila_meta)^2 + (col_actual - col_meta)^2)
```

## Ejecución

Para correr el programa:

```bash
python main.py
```

## Opciones del menú

1. BFS  
2. DFS  
3. Greedy + Manhattan  
4. Greedy + Euclidiana  
5. A* + Manhattan  
6. A* + Euclidiana  
7. Exportar resultados

## Resultados que se muestran

Para cada ejecución los resulltados son:

- largo del camino
- nodos explorados
- tiempo de ejecución
- branching factor

Además, el laberinto se imprime en terminal con estas marcas:

- `X` = nodos explorados
- `Y` = camino final
- `0`, `1`, `2`, `3` = valores originales del laberinto

## Archivo base

El laberinto principal se carga desde:

```text
test_maze.txt
```

Si se quiere probar otro archivo, solo hay que cambiar el nombre en `main.py`.

## Exportación

Los resultados se pueden guardar en:

```text
resultados.txt
```

Ahí se almacenan las métricas obtenidas en las ejecuciones realizadas.
