
"""
Módulo compartido: construcción y visualización del grafo
de la red InterConexión S.A.
"""

import random
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


def crear_grafo_interconexion(
    n_servidores: int, # número de servidores (lado izquierdo)
    n_terminales: int, # número de terminales (lado derecho)
    densidad: float = 0.5, # fracción de conexiones posibles que se crean [0, 1]
    peso_min: int = 1,     # rango de pesos de las aristas
    peso_max: int = 20,    # rango de pesos de las aristas
    semilla: int = 42) -> tuple:  # semilla para reproducibilidad
    """
    Crea un grafo bipartito ponderado que modela la red de
    InterConexión S.A.

    Nodos izquierda : Servidores  (S0, S1, ...)
    Nodos derecha   : Terminales  (T0, T1, ...)
    Aristas         : Canales de comunicación con peso = costo/latencia

    Retorna
    (G, servidores, terminales)
    """
    rng = random.Random(semilla)
    G = nx.Graph()

    servidores = [f"S{i}" for i in range(n_servidores)]
    terminales = [f"T{j}" for j in range(n_terminales)]

    G.add_nodes_from(servidores, bipartite=0, tipo="servidor")
    G.add_nodes_from(terminales, bipartite=1, tipo="terminal")

    for s in servidores:
        for t in terminales:
            if rng.random() < densidad:
                w = rng.randint(peso_min, peso_max)
                G.add_edge(s, t, weight=w)

    return G, servidores, terminales


def visualizar_grafo(G, servidores, terminales, matching=None,
    titulo="Red InterConexión S.A.", ax=None):
    """
    Dibuja el grafo bipartito con el matching resaltado en rojo.


    G          : grafo networkx
    servidores : lista de nodos izquierda
    terminales : lista de nodos derecha
    matching   : dict {servidor: terminal} con el emparejamiento
    titulo     : título del gráfico
    ax         : eje de matplotlib (opcional)
    """
    pos = {}
    for i, s in enumerate(servidores):
        pos[s] = (0, i)
    for j, t in enumerate(terminales):
        pos[t] = (2, j)

    matching_edges = set()
    if matching:
        for u, v in matching.items():
            if v is not None:
                matching_edges.add((u, v))
                matching_edges.add((v, u))

    edge_colors, edge_widths = [], []
    for u, v in G.edges():
        if (u, v) in matching_edges or (v, u) in matching_edges:
            edge_colors.append("#e74c3c")
            edge_widths.append(3.5)
        else:
            edge_colors.append("#bdc3c7")
            edge_widths.append(0.8)

    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 5))

    node_colors = [
        "#2ecc71" if G.nodes[n]["tipo"] == "servidor" else "#3498db"
        for n in G.nodes()
    ]

    nx.draw(G, pos, ax=ax, with_labels=True,
            node_color=node_colors, node_size=700,
            edge_color=edge_colors, width=edge_widths,
            font_size=9, font_color="white", font_weight="bold")

    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(
    G, pos, edge_labels=labels,ax=ax, font_size=7)

    ax.set_title(titulo, fontweight="bold", fontsize=11)
    p1 = mpatches.Patch(color="#2ecc71", label="Servidores")
    p2 = mpatches.Patch(color="#3498db", label="Terminales")
    p3 = mpatches.Patch(color="#e74c3c", label="Matching")
    ax.legend(handles=[p1, p2, p3], loc="upper right", fontsize=8)
