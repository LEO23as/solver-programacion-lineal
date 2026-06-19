import numpy as np

def encontrar_vertices(A, b):
    m = len(A)
    n = len(A[0])

    if n != 2:
        print("  ⚠ El método gráfico solo aplica para 2 variables.")
        return []

    # Todas las líneas: restricciones + ejes (x1=0, x2=0)
    lineas = [(A[i][0], A[i][1], b[i]) for i in range(m)]
    lineas.append((1.0, 0.0, 0.0))  # x1 = 0
    lineas.append((0.0, 1.0, 0.0))  # x2 = 0

    vertices = []
    for i in range(len(lineas)):
        for j in range(i + 1, len(lineas)):
            a1, b1, c1 = lineas[i]
            a2, b2, c2 = lineas[j]
            det = a1 * b2 - a2 * b1
            if abs(det) < 1e-10:
                continue
            x1 = (c1 * b2 - c2 * b1) / det
            x2 = (a1 * c2 - a2 * c1) / det
            if x1 < -1e-6 or x2 < -1e-6:
                continue
            # Verificar factibilidad en todas las restricciones
            factible = all(A[k][0] * x1 + A[k][1] * x2 <= b[k] + 1e-6 for k in range(m))
            if factible:
                vertices.append((max(0.0, x1), max(0.0, x2)))

    # Deduplicar
    unicos = []
    for v in vertices:
        if not any(abs(v[0] - u[0]) < 0.01 and abs(v[1] - u[1]) < 0.01 for u in unicos):
            unicos.append(v)

    return unicos

def evaluar_vertices(vertices, c, maximizar=True):
    evaluados = [(v[0], v[1], c[0] * v[0] + c[1] * v[1]) for v in vertices]

    print("\n" + "=" * 50)
    print("  MÉTODO GRÁFICO — VÉRTICES DE LA REGIÓN FACTIBLE")
    print("=" * 50)
    print(f"\n  {'x1':>10}  {'x2':>10}  {'Z':>12}")
    print("  " + "-" * 36)

    optimo = max(evaluados, key=lambda v: v[2]) if maximizar else min(evaluados, key=lambda v: v[2])

    for v in evaluados:
        marca = "  ← ÓPTIMO" if v == optimo else ""
        print(f"  {v[0]:>10.4f}  {v[1]:>10.4f}  {v[2]:>12.4f}{marca}")

    print(f"\n  Solución óptima:")
    print(f"    x1 = {optimo[0]:.4f}")
    print(f"    x2 = {optimo[1]:.4f}")
    print(f"    Z  = {optimo[2]:.4f}\n")

    return evaluados, optimo

def ordenar_hull(vertices):
    """Ordena vértices en sentido antihorario para dibujar el polígono."""
    if not vertices:
        return vertices
    cx = sum(v[0] for v in vertices) / len(vertices)
    cy = sum(v[1] for v in vertices) / len(vertices)
    return sorted(vertices, key=lambda v: np.arctan2(v[1] - cy, v[0] - cx))