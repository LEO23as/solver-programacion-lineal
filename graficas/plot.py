import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Polygon
from metodos.grafico import ordenar_hull

COLORES = ["#e74c3c", "#2980b9", "#27ae60", "#8e44ad", "#f39c12", "#16a085"]

def graficar(c, A, b, evaluados, optimo, maximizar=True):
    m = len(A)
    vertices = [(v[0], v[1]) for v in evaluados]

    # Límites del gráfico
    x_max = max((v[0] for v in vertices), default=10) * 1.5 + 5
    y_max = max((v[1] for v in vertices), default=10) * 1.5 + 5

    fig, ax = plt.subplots(figsize=(9, 7))
    x_vals = np.linspace(0, x_max, 500)

    # Dibujar líneas de restricción
    for idx in range(m):
        a1, a2 = A[idx][0], A[idx][1]
        rhs = b[idx]
        color = COLORES[idx % len(COLORES)]
        label = f"R{idx+1}: {a1}x₁ + {a2}x₂ ≤ {rhs}"

        if abs(a2) > 1e-9:
            y_vals = (rhs - a1 * x_vals) / a2
            ax.plot(x_vals, y_vals, color=color, linewidth=2, label=label)
        else:
            if abs(a1) > 1e-9:
                xv = rhs / a1
                ax.axvline(x=xv, color=color, linewidth=2, label=label)

    # Sombrear región factible
    if len(vertices) >= 3:
        hull = ordenar_hull(vertices)
        poly = Polygon(hull, closed=True, alpha=0.20,
                       facecolor="#3498db", edgecolor="#2980b9", linewidth=1.2)
        ax.add_patch(poly)

    # Marcar todos los vértices
    for v in evaluados:
        ax.plot(v[0], v[1], "o", color="#2c3e50", markersize=7, zorder=5)
        ax.annotate(
            f"({v[0]:.1f}, {v[1]:.1f})\nZ={v[2]:.1f}",
            xy=(v[0], v[1]),
            xytext=(8, 8),
            textcoords="offset points",
            fontsize=8.5,
            color="#2c3e50",
            bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.7, ec="none")
        )

    # Marcar punto óptimo
    ax.plot(optimo[0], optimo[1], "*", color="#e74c3c", markersize=20,
            zorder=6, label=f"Óptimo: Z = {optimo[2]:.2f}")

    # Línea de la función objetivo pasando por el óptimo (isoprofit)
    z_opt = optimo[2]
    if abs(c[1]) > 1e-9:
        y_obj = (z_opt - c[0] * x_vals) / c[1]
        ax.plot(x_vals, y_obj, "--", color="#e74c3c", linewidth=1.5,
                alpha=0.7, label=f"Z = {c[0]}x₁ + {c[1]}x₂ = {z_opt:.1f}")

    # Ejes y formato
    ax.set_xlim(0, x_max)
    ax.set_ylim(0, y_max)
    ax.set_xlabel("x₁", fontsize=13)
    ax.set_ylabel("x₂", fontsize=13)
    titulo = "MAX" if maximizar else "MIN"
    ax.set_title(
        f"Método Gráfico — Región Factible y Solución Óptima ({titulo})",
        fontsize=13, fontweight="bold", pad=14
    )
    ax.legend(loc="upper right", fontsize=9, framealpha=0.9)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.axhline(0, color="black", linewidth=0.9)
    ax.axvline(0, color="black", linewidth=0.9)

    plt.tight_layout()
    plt.show()