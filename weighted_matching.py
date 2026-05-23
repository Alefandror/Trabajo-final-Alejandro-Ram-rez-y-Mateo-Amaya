"""
Mateo Amaya Moreno - 2250921

Emparejamiento de peso máximo en grafos bipartitos ponderados.
Complejidad: O(V³)
"""

import numpy as np
from scipy.optimize import linear_sum_assignment
import networkx as nx


class WeightedMaxMatching:
    """
    Aplicación InterConexión S.A.:
        Maximiza el PESO TOTAL (costo/beneficio) de los canales
        asignados — elige los enlaces más rentables o de mayor
        capacidad para la red.
    """

    def __init__(self, G: nx.Graph, izquierda: list, derecha: list):
        """
        G          : grafo bipartito ponderado (networkx)
        izquierda  : lista de nodos del lado izquierdo (servidores)
        derecha    : lista de nodos del lado derecho (terminales)
        """
        self.G = G
        self.izquierda = izquierda
        self.derecha = derecha
        self._matching = {}
        self._matriz = None

    def ejecutar(self) -> dict:
        """
        Construye la matriz de beneficios y aplica la asignación
        óptima para maximizar el peso total del matching.
        Retorna dict {servidor: terminal, ...}.
        """
        n = len(self.izquierda)
        m = len(self.derecha)

        # Matriz de beneficios (0 si no existe la arista)
        self._matriz = np.zeros((n, m))
        for i, s in enumerate(self.izquierda):
            for j, t in enumerate(self.derecha):
                if self.G.has_edge(s, t):
                    self._matriz[i][j] = self.G[s][t]["weight"]

        # linear_sum_assignment minimiza; negamos para maximizar
        filas, cols = linear_sum_assignment(-self._matriz)

        self._matching = {}
        for i, j in zip(filas, cols):
            if self._matriz[i][j] > 0:   # solo si existe la arista
                self._matching[self.izquierda[i]] = self.derecha[j]

        return self._matching

    def cardinalidad(self) -> int:
        """Número de pares en el matching."""
        return len(self._matching)

    def peso_total(self) -> float:
        """Peso acumulado de las aristas en el matching."""
        return sum(
            self.G[u][v]["weight"]
            for u, v in self._matching.items()
        )
