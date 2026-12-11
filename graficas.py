# graficas.py
#
# Genera dos graficas con los resultados del experimento:
#   1. Tiempo promedio segun la cantidad de procesos.
#   2. Speedup obtenido vs el speedup ideal.
#
# El "speedup ideal" supone que con 4 procesos el programa va 4 veces mas
# rapido. En la practica no se alcanza, porque crear los procesos, repartir
# el trabajo y unir los resultados tambien toma tiempo.

import os

import matplotlib
matplotlib.use("Agg")  # guarda las imagenes sin abrir ventanas
import matplotlib.pyplot as plt


def hacer_graficas(filas, carpeta):
    procesos = [fila["procesos"] for fila in filas]
    tiempos = [fila["tiempo_promedio"] for fila in filas]
    speedups = [fila["speedup"] for fila in filas]

    # ---- Grafica 1: tiempos ----
    plt.figure(figsize=(7, 4.5))
    etiquetas = [str(p) for p in procesos]
    barras = plt.bar(etiquetas, tiempos, color="#4C72B0")
    plt.bar_label(barras, fmt="%.2f s")
    plt.title("Tiempo promedio segun la cantidad de procesos")
    plt.xlabel("Cantidad de procesos (1 = secuencial)")
    plt.ylabel("Tiempo (segundos)")
    plt.tight_layout()
    ruta1 = os.path.join(carpeta, "grafica_tiempos.png")
    plt.savefig(ruta1, dpi=120)
    plt.close()

    # ---- Grafica 2: speedup real vs ideal ----
    plt.figure(figsize=(7, 4.5))
    plt.plot(procesos, procesos, "--", color="gray", label="Speedup ideal")
    plt.plot(procesos, speedups, "o-", color="#DD8452", label="Speedup obtenido")
    for p, s in zip(procesos, speedups):
        plt.annotate(f"{s:.2f}x", (p, s), textcoords="offset points", xytext=(0, 8), ha="center")
    plt.title("Speedup: real vs ideal")
    plt.xlabel("Cantidad de procesos")
    plt.ylabel("Speedup (veces mas rapido)")
    plt.xticks(procesos)
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    ruta2 = os.path.join(carpeta, "grafica_speedup.png")
    plt.savefig(ruta2, dpi=120)
    plt.close()

    print("Graficas guardadas en", ruta1, "y", ruta2)
