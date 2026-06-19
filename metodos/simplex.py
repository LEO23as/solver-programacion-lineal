import numpy as np

def nombre_var(idx, n):
    return f"x{idx+1}" if idx < n else f"s{idx-n+1}"

def imprimir_tableau(T, basis, n, m, pivot=None):
    W = n + m + 1
    encabezados = [f"x{i+1}" for i in range(n)] + [f"s{i+1}" for i in range(m)] + ["b"]

    ancho = 10
    print("\n  Base    |", end="")
    for h in encabezados:
        print(f" {h:^{ancho}}", end="")
    print()
    print("  " + "-" * (10 + W * (ancho + 1)))

    for i in range(m):
        bv = nombre_var(basis[i], n)
        print(f"  {bv:^6}  |", end="")
        for j in range(W):
            marca = "*" if pivot and i == pivot[0] and j == pivot[1] else " "
            print(f"{marca}{T[i, j]:^{ancho}.3f}", end="")
        print()

    print("  " + "-" * (10 + W * (ancho + 1)))
    print(f"  {'Z':^6}  |", end="")
    for j in range(W):
        print(f"  {T[m, j]:^{ancho}.3f}", end="")
    print("\n")

def resolver_simplex(c_orig, A, b, maximizar=True):
    c = list(c_orig) if maximizar else [-v for v in c_orig]
    m = len(A)
    n = len(c)
    W = n + m + 1

    # Construir tableau inicial
    T = np.zeros((m + 1, W))
    for i in range(m):
        T[i, :n] = A[i]
        T[i, n + i] = 1.0
        T[i, -1] = b[i]
    # Fila objetivo negada
    T[m, :n] = [-v for v in c]

    basis = list(range(n, n + m))

    print("\n" + "=" * 55)
    print("  MÉTODO SIMPLEX — PASO A PASO")
    print("=" * 55)
    print(imprimir_tableau(T, basis, n, m, pivot=None))
    imprimir_tableau(T, basis, n, m)

    for iteracion in range(50):
        # Columna pivote: más negativo en fila Z
        fila_z = T[m, :-1]
        pc = int(np.argmin(fila_z))
        if fila_z[pc] >= -1e-9:
            print("  ✅ Solución óptima alcanzada.\n")
            break

        # Fila pivote: razón mínima positiva
        pr = -1
        min_razon = np.inf
        for i in range(m):
            if T[i, pc] > 1e-9:
                razon = T[i, -1] / T[i, pc]
                if razon < min_razon:
                    min_razon = razon
                    pr = i

        if pr == -1:
            print("  ⚠ Solución no acotada.")
            return None, None

        entra = nombre_var(pc, n)
        sale  = nombre_var(basis[pr], n)
        print(f"  Iteración {iteracion+1}:  Entra → {entra}   |   Sale → {sale}")
        print(f"  Elemento pivote: fila {pr+1}, columna {pc+1}  (valor = {T[pr, pc]:.3f})\n")

        # Pivoteo (Gauss-Jordan)
        T[pr] /= T[pr, pc]
        for i in range(m + 1):
            if i != pr:
                T[i] -= T[i, pc] * T[pr]

        basis[pr] = pc
        imprimir_tableau(T, basis, n, m, pivot=(pr, pc))

    # Extraer solución
    x = np.zeros(n)
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i, -1]

    z = T[m, -1]
    if not maximizar:
        z = -z

    print("  SOLUCIÓN ÓPTIMA:")
    for i in range(n):
        print(f"    x{i+1} = {x[i]:.4f}")
    print(f"    Z  = {z:.4f}\n")

    return x, z