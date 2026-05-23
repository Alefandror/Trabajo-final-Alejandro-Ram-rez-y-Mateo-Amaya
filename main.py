"""Ejecuta ambos algoritmos sobre los mismos grafos de prueba
y genera la tabla comparativa final."""

import time
import matplotlib.pyplot as plt

from grafo_interconexion import crear_grafo_interconexion, visualizar_grafo
from hopcroft_karp import HopcroftKarp
from weighted_matching import WeightedMaxMatching


# Función de benchmarking

def benchmark(G, servidores, terminales, etiqueta="Escenario"):
    """
    Corre ambos algoritmos sobre el mismo grafo,
    mide tiempo de ejecución y muestra resultados.
    """
    print(f"\n{'═'*55}")
    print(f"  {etiqueta}")
    print(f"  Nodos: {G.number_of_nodes()}  |  Aristas: {G.number_of_edges()}")
    print(f"  Servidores: {len(servidores)}  |  Terminales: {len(terminales)}")
    print(f"{'═'*55}")

    # ── Hopcroft-Karp ──────────────────────────────────────
    hk = HopcroftKarp(G, servidores, terminales)
    t0 = time.perf_counter()
    matching_hk = hk.ejecutar()
    t_hk = (time.perf_counter() - t0) * 1000  # ms

    print(f"\n  [Hopcroft-Karp]")
    print(f"    Pares asignados : {hk.cardinalidad()}")
    print(f"    Peso total      : {hk.peso_total()}")
    print(f"    Tiempo          : {t_hk:.4f} ms")
    print(f"    Matching        : {matching_hk}")

    # ── Weighted Maximum Matching ──────────────────────────
    wmm = WeightedMaxMatching(G, servidores, terminales)
    t0 = time.perf_counter()
    matching_wmm = wmm.ejecutar()
    t_wmm = (time.perf_counter() - t0) * 1000  # ms

    print(f"\n  [Weighted Max Matching]")
    print(f"    Pares asignados : {wmm.cardinalidad()}")
    print(f"    Peso total      : {wmm.peso_total()}")
    print(f"    Tiempo          : {t_wmm:.4f} ms")
    print(f"    Matching        : {matching_wmm}")

    return {
        "hk":  {"matching": matching_hk,  "cardinalidad": hk.cardinalidad(),
                "peso": hk.peso_total(),  "tiempo_ms": t_hk},
        "wmm": {"matching": matching_wmm, "cardinalidad": wmm.cardinalidad(),
                "peso": wmm.peso_total(), "tiempo_ms": t_wmm},
    }


# 
# MAIN
# 

if __name__ == "__main__":

    print("\n" + "█"*55)
    print("  INTERCONEXIÓN S.A. — Duelo de Algoritmos")
    print("  UIS · Estructuras de Datos 2026-1")
    print("█"*55)

    
    # ESCENARIO A — Grafo pequeño (5 servidores + 5 terminales)
    
    G_A, srv_A, ter_A = crear_grafo_interconexion(
        n_servidores=5, n_terminales=5,
        densidad=0.7, semilla=42
    )
    res_A = benchmark(G_A, srv_A, ter_A,
                    etiqueta="ESCENARIO A — Grafo Pequeño (10 nodos)")

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    visualizar_grafo(G_A, srv_A, ter_A,
                    matching=res_A["hk"]["matching"],
                    titulo="Escenario A — Hopcroft-Karp", ax=axes[0])
    visualizar_grafo(G_A, srv_A, ter_A,
                    matching=res_A["wmm"]["matching"],
                    titulo="Escenario A — Weighted Max Matching", ax=axes[1])
    plt.suptitle("Escenario A: Grafo pequeño (10 nodos)",
                fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.savefig("escenario_A.png", dpi=150, bbox_inches="tight")
    plt.show()

    
    # ESCENARIO B — Grafo denso K(6,6) — todas las conexiones posibles
    
    G_B, srv_B, ter_B = crear_grafo_interconexion(
        n_servidores=6, n_terminales=6,
        densidad=1.0, semilla=7
    )
    res_B = benchmark(G_B, srv_B, ter_B,
                    etiqueta="ESCENARIO B — Grafo Denso K(6,6) — 36 aristas")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    visualizar_grafo(G_B, srv_B, ter_B,
                    matching=res_B["hk"]["matching"],
                    titulo="Escenario B — Hopcroft-Karp", ax=axes[0])
    visualizar_grafo(G_B, srv_B, ter_B,
                    matching=res_B["wmm"]["matching"],
                    titulo="Escenario B — Weighted Max Matching", ax=axes[1])
    plt.suptitle("Escenario B: Grafo denso K(6,6)",
                fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.savefig("escenario_B.png", dpi=150, bbox_inches="tight")
    plt.show()

    
    # ANÁLISIS DE SENSIBILIDAD — Pesos negativos (subsidios)
    
    print(f"\n{'─'*55}")
    print("  ANÁLISIS DE SENSIBILIDAD: Pesos negativos (subsidios)")
    print(f"{'─'*55}")

    G_neg, srv_neg, ter_neg = crear_grafo_interconexion(
        n_servidores=4, n_terminales=4,
        densidad=0.8, peso_min=-10, peso_max=10, semilla=99
    )

    print("\n  Aristas con pesos negativos (subsidios):")
    for u, v, d in G_neg.edges(data=True):
        if d["weight"] < 0:
            print(f"    {u} — {v}  peso={d['weight']}")

    print("\n  → Hopcroft-Karp IGNORA los pesos: funciona sin cambios.")
    print("  → Weighted Max Matching excluye aristas negativas.")

    hk_neg = HopcroftKarp(G_neg, srv_neg, ter_neg)
    hk_neg.ejecutar()
    print(f"\n  [HK ] Cardinalidad={hk_neg.cardinalidad()}, "
        f"Peso={hk_neg.peso_total()}")

    # WMM solo sobre aristas de peso ≥ 0
    G_neg_filtrado = G_neg.copy()
    aristas_neg = [(u, v) for u, v, d in G_neg.edges(data=True)
                if d["weight"] < 0]
    G_neg_filtrado.remove_edges_from(aristas_neg)

    wmm_neg = WeightedMaxMatching(G_neg_filtrado, srv_neg, ter_neg)
    wmm_neg.ejecutar()
    print(f"  [WMM] Cardinalidad={wmm_neg.cardinalidad()}, "
        f"Peso={wmm_neg.peso_total()} (aristas negativas excluidas)")

    
    # TABLA COMPARATIVA FINAL
    
    print(f"\n{'═'*55}")
    print("  TABLA COMPARATIVA FINAL")
    print(f"{'═'*55}")
    print(f"  {'Métrica':<30} {'HK':>10} {'WMM':>10}")
    print(f"  {'─'*50}")

    filas = [
        ("Escenario A — Cardinalidad", res_A, "cardinalidad"),
        ("Escenario A — Peso total",   res_A, "peso"),
        ("Escenario A — Tiempo (ms)",  res_A, "tiempo_ms"),
        ("Escenario B — Cardinalidad", res_B, "cardinalidad"),
        ("Escenario B — Peso total",   res_B, "peso"),
        ("Escenario B — Tiempo (ms)",  res_B, "tiempo_ms"),
    ]
    for label, res, key in filas:
        v_hk  = round(res["hk"][key],  4) if isinstance(res["hk"][key],  float) else res["hk"][key]
        v_wmm = round(res["wmm"][key], 4) if isinstance(res["wmm"][key], float) else res["wmm"][key]
        print(f"  {label:<30} {str(v_hk):>10} {str(v_wmm):>10}")

    print(f"\n  Complejidad teórica:")
    print(f"  {'Hopcroft-Karp':<30} {'O(E·√V)':>10}")
    print(f"  {'Weighted Max Matching':<30} {'O(V³)':>10}")
    print(f"\n  Soporta pesos negativos:")
    print(f"  {'Hopcroft-Karp':<30} {'Sí (ignora pesos)':>18}")
    print(f"  {'Weighted Max Matching':<30} {'No (requiere ≥ 0)':>18}")
    print(f"{'═'*55}")
    print("\n  Listo. Archivos generados: escenario_A.png, escenario_B.png\n")
