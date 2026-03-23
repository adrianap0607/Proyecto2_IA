from dataclasses import dataclass
from typing import Optional, Any


@dataclass
class Nodo:
    Estado: Any
    Padre: Optional["Nodo"]
    Accion: Optional[Any]
    CostoCamino: float = 0.0

    def camino_estados(self):
        estados = []
        n = self
        while n is not None:
            estados.append(n.Estado)
            n = n.Padre
        return list(reversed(estados))

    def camino_acciones(self):
        acciones = []
        n = self
        while n is not None and n.Padre is not None:
            acciones.append(n.Accion)
            n = n.Padre
        return list(reversed(acciones))