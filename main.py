# main.py
#
# Programa para la demostracion en vivo.
# Busca los primos de 1 hasta N con la version secuencial y con la paralela,
# muestra el tiempo de cada una y calcula el speedup y la eficiencia.
#
# Uso:
#   python main.py              -> busca hasta 2.000.000 con 4 procesos
#   python main.py 5000000 8    -> busca hasta 5.000.000 con 8 procesos

import os
import sys

from buscadores import BuscadorSecuencial, BuscadorParalelo, medir_tiempo


def con_puntos(numero):
    # Agrega puntos de miles para facilitar la lectura: 2000000 -> 2.000.000
    return f"{numero:,}".replace(",", ".")


def main():
    # Valores por defecto
    hasta = 2_000_000
    procesos = 4

    # Si se pasan valores al ejecutar el programa, se usan esos
    if len(sys.argv) >= 2:
        hasta = int(sys.argv[1])
    if len(sys.argv) >= 3:
        procesos = int(sys.argv[2])

    print("=" * 55)
    print(" BUSQUEDA DE NUMEROS PRIMOS: SECUENCIAL VS PARALELO")
    print("=" * 55)
    print("Rango a revisar:      1 hasta", con_puntos(hasta))
    print("Nucleos de este PC:  ", os.cpu_count())
    print()

    # Se crean las dos estrategias
    secuencial = BuscadorSecuencial()
    paralelo = BuscadorParalelo(procesos)

    # --- Version secuencial ---
    print("[1]", secuencial.nombre, "...")
    primos_sec, tiempo_sec = medir_tiempo(secuencial, 1, hasta)
    print("    Primos encontrados:", con_puntos(len(primos_sec)))
    print(f"    Tiempo: {tiempo_sec:.2f} segundos")
    print()

    # --- Version paralela ---
    print("[2]", paralelo.nombre, "...")
    primos_par, tiempo_par = medir_tiempo(paralelo, 1, hasta)
    print("    Primos encontrados:", con_puntos(len(primos_par)))
    print(f"    Tiempo: {tiempo_par:.2f} segundos")
    print()

    # --- Comparacion ---
    # Speedup: cuantas veces mas rapida fue la version paralela
    # Eficiencia: que tanto se aprovecha cada proceso (100% seria lo ideal)
    speedup = tiempo_sec / tiempo_par
    eficiencia = speedup / procesos

    print("-" * 55)
    print(f"Speedup:     {speedup:.2f}x  (la version paralela fue {speedup:.2f} veces mas rapida)")
    print(f"Eficiencia:  {eficiencia * 100:.1f}%")

    # Se verifica que ambas versiones encontraron exactamente los mismos primos
    if primos_sec == primos_par:
        print("Resultados:  iguales en las dos versiones")
    else:
        print("Resultados:  ERROR, las dos versiones dieron resultados distintos")

    print("Ultimos 5 primos encontrados:", primos_par[-5:])
    print("-" * 55)


# Este if es OBLIGATORIO al usar multiprocessing.
# En Mac y Windows cada proceso nuevo vuelve a leer este archivo desde el
# principio. Sin este if, cada proceso volveria a llamar main() y crearia
# mas procesos sin fin.
if __name__ == "__main__":
    main()
