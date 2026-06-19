import sys
import os

# Para que Python encuentre los módulos locales
sys.path.insert(0, os.path.dirname(__file__))

from utils.entrada import pedir_datos
from metodos.simplex import resolver_simplex
from metodos.grafico import encontrar_vertices, evaluar_vertices
from graficas.plot import graficar

def main():
    while True:
        c, A, b, maximizar, opcion, n, m = pedir_datos()

        # ---- SIMPLEX ----
        if opcion in ("1", "3"):
            resolver_simplex(c, A, b, maximizar)

        # ---- GRÁFICO ----
        if opcion in ("2", "3"):
            if n != 2:
                print("\n  ⚠ El método gráfico solo aplica para 2 variables. Se omite.\n")
            else:
                vertices = encontrar_vertices(A, b)
                if not vertices:
                    print("  ⚠ No se encontró región factible.\n")
                else:
                    evaluados, optimo = evaluar_vertices(vertices, c, maximizar)
                    graficar(c, A, b, evaluados, optimo, maximizar)

        # ---- Repetir o salir ----
        print("\n" + "=" * 50)
        otra = input("  ¿Resolver otro problema? (s/n) [s]: ").strip().lower()
        if otra == "n":
            print("\n  ¡Hasta luego!\n")
            break

if __name__ == "__main__":
    main()