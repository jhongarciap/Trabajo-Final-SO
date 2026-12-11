# experimento.py
#
# Mediciones para el informe.
#
# Pasos:
#   1. Ejecuta la version secuencial (linea base).
#   2. Ejecuta la version paralela con 2, 4 y 8 procesos.
#   3. Repite cada prueba varias veces y calcula el promedio, porque el
#      tiempo varia un poco en cada ejecucion (el sistema operativo tambien
#      atiende otras tareas al mismo tiempo).
#   4. Calcula speedup y eficiencia.
#   5. Guarda todo en resultados/resultados.csv y genera las graficas.
#
# Uso:
#   python experimento.py            -> busca hasta 5.000.000
#   python experimento.py 1000000    -> busca hasta 1.000.000 (mas rapido)

import csv
import os
import sys

from buscadores import BuscadorSecuencial, BuscadorParalelo, medir_tiempo

# ----------------- Configuracion del experimento -----------------
HASTA = 5_000_000
PROCESOS_A_PROBAR = [2, 4, 8]
REPETICIONES = 3
CARPETA_RESULTADOS = "resultados"
# -----------------------------------------------------------------


def tiempo_promedio(buscador, hasta):
    # Ejecuta el buscador varias veces y devuelve el tiempo promedio
    tiempos = []
    for i in range(REPETICIONES):
        primos, tiempo = medir_tiempo(buscador, 1, hasta)
        tiempos.append(tiempo)
        print(f"   intento {i + 1}: {tiempo:.2f} s")
    promedio = sum(tiempos) / len(tiempos)
    return promedio, len(primos)


def main():
    hasta = HASTA
    if len(sys.argv) >= 2:
        hasta = int(sys.argv[1])

    print("Experimento: primos del 1 al", hasta)
    print("Nucleos de este PC:", os.cpu_count())
    print("Repeticiones por prueba:", REPETICIONES)
    print()

    # Lista con una fila por cada prueba
    filas = []

    # --- Linea base: version secuencial ---
    secuencial = BuscadorSecuencial()
    print(secuencial.nombre)
    tiempo_sec, cantidad = tiempo_promedio(secuencial, hasta)
    print(f"   promedio: {tiempo_sec:.2f} s  ({cantidad} primos)")
    print()

    filas.append({
        "procesos": 1,
        "tiempo_promedio": round(tiempo_sec, 4),
        "speedup": 1.0,
        "eficiencia": 1.0,
    })

    # --- Version paralela con distintas cantidades de procesos ---
    for p in PROCESOS_A_PROBAR:
        paralelo = BuscadorParalelo(p)
        print(paralelo.nombre)
        tiempo_par, cantidad = tiempo_promedio(paralelo, hasta)

        speedup = tiempo_sec / tiempo_par
        eficiencia = speedup / p
        print(f"   promedio: {tiempo_par:.2f} s  | speedup {speedup:.2f}x | eficiencia {eficiencia * 100:.1f}%")
        print()

        filas.append({
            "procesos": p,
            "tiempo_promedio": round(tiempo_par, 4),
            "speedup": round(speedup, 4),
            "eficiencia": round(eficiencia, 4),
        })

    # --- Guardar resultados en un CSV ---
    os.makedirs(CARPETA_RESULTADOS, exist_ok=True)
    ruta_csv = os.path.join(CARPETA_RESULTADOS, "resultados.csv")

    with open(ruta_csv, "w", newline="") as archivo:
        columnas = ["procesos", "tiempo_promedio", "speedup", "eficiencia"]
        escritor = csv.DictWriter(archivo, fieldnames=columnas)
        escritor.writeheader()
        escritor.writerows(filas)

    print("Resultados guardados en", ruta_csv)

    # --- Generar las graficas ---
    # graficas se importa aqui y no al inicio del archivo a proposito.
    # En Mac y Windows cada proceso nuevo vuelve a leer este archivo, y si
    # matplotlib estuviera importado arriba, CADA proceso perderia casi
    # 2 segundos cargandolo sin necesitarlo, lo que empeoraba el speedup.
    from graficas import hacer_graficas
    hacer_graficas(filas, CARPETA_RESULTADOS)


# Obligatorio con multiprocessing (ver explicacion en main.py)
if __name__ == "__main__":
    main()
