"""
Alejandro ramírez mejía - 2250930

Emparejamiento máximo en grafos bipartitos no ponderados.
Complejidad: O(E · √V)
"""

from collections import deque
import networkx as nx


class HopcroftKarp:
    """
    Aplicación InterConexión S.A.:
        Maximiza la CANTIDAD de pares servidor-terminal
        conectados, sin considerar el costo del canal.
    """

    INF = float("inf")

    def __init__(self, G: nx.Graph, izquierda: list, derecha: list):
        """
        G          : grafo bipartito ponderado (networkx)
        izquierda  : lista de nodos del lado izquierdo (servidores)
        derecha    : lista de nodos del lado derecho (terminales)
        """
        self.G = G
        self.izquierda = izquierda
        self.derecha = derecha
        self.par_izq = {u: None for u in izquierda}
        self.par_der = {v: None for v in derecha}
        self.dist = {}

    def _bfs(self) -> bool:
        """BFS por capas para encontrar caminos de aumento."""
        cola = deque()
        for u in self.izquierda:
            if self.par_izq[u] is None:
                self.dist[u] = 0
                cola.append(u)
            else:
                self.dist[u] = self.INF

        encontrado = False
        while cola:
            u = cola.popleft()
            for v in self.G.neighbors(u):
                w = self.par_der.get(v)
                if w is None:
                    encontrado = True
                elif self.dist.get(w, self.INF) == self.INF:
                    self.dist[w] = self.dist[u] + 1
                    cola.append(w)
        return encontrado

    def _dfs(self, u) -> bool:
        """DFS que augmenta a lo largo de un camino libre."""
        for v in self.G.neighbors(u):
            w = self.par_der.get(v)
            if w is None or (
                self.dist.get(w, self.INF) == self.dist[u] + 1
                and self._dfs(w)
            ):
                self.par_izq[u] = v
                self.par_der[v] = u
                return True
        self.dist[u] = self.INF
        return False

    def ejecutar(self) -> dict:
        """
        Ejecuta el algoritmo y retorna el matching como dict
        {servidor: terminal, ...}.
        """
        while self._bfs():
            for u in self.izquierda:
                if self.par_izq[u] is None:
                    self._dfs(u)

        return {u: v for u, v in self.par_izq.items() if v is not None}

    def cardinalidad(self) -> int:
        """Número de pares en el matching."""
        return sum(1 for v in self.par_izq.values() if v is not None)

    def peso_total(self) -> float:
        """Peso acumulado de las aristas en el matching."""
        return sum(
            self.G[u][v]["weight"]
            for u, v in self.par_izq.items()
            if v is not None
        )
