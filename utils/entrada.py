def pedir_datos():
    print("\n" + "=" * 50)
    print("   SOLVER DE PROGRAMACIÓN LINEAL")
    print("=" * 50)

    tipo = input("\n¿Maximizar o minimizar? (max/min) [max]: ").strip().lower()
    maximizar = tipo != "min"

    n = int(input("Número de variables (x1, x2, ...): ").strip())
    m = int(input("Número de restricciones: ").strip())

    print(f"\n--- Función objetivo ({'MAX' if maximizar else 'MIN'}) ---")
    c = []
    for i in range(n):
        val = float(input(f"  Coeficiente de x{i+1}: "))
        c.append(val)

    print("\n--- Restricciones (forma: a1*x1 + a2*x2 + ... <= b) ---")
    A = []
    b = []
    for i in range(m):
        print(f"\n  Restricción {i+1}:")
        fila = []
        for j in range(n):
            val = float(input(f"    Coeficiente de x{j+1}: "))
            fila.append(val)
        A.append(fila)
        rhs = float(input(f"    Lado derecho (b{i+1}): "))
        b.append(rhs)

    print("\n¿Qué método deseas usar?")
    print("  1. Solo Simplex")
    print("  2. Solo Gráfico (solo para 2 variables)")
    print("  3. Ambos métodos")
    opcion = input("Opción [3]: ").strip() or "3"

    return c, A, b, maximizar, opcion, n, m