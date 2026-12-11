# buscadores.py
#
# Patron Strategy: la version secuencial y la paralela tienen el mismo
# metodo buscar(), asi que se pueden intercambiar sin cambiar el resto
# del programa.

import time
from multiprocessing import Pool

from primos import buscar_primos_en_rango


class BuscadorPrimos:
    # Clase base: todo buscador debe tener un metodo buscar()

    nombre = "Buscador generico"

    def buscar(self, inicio, fin):
        raise NotImplementedError("Cada buscador debe implementar el metodo buscar()")


# ---------------------------------------------------------------------------
# Estrategia 1: version secuencial
# ---------------------------------------------------------------------------

class BuscadorSecuencial(BuscadorPrimos):
    nombre = "Secuencial (1 proceso)"

    def buscar(self, inicio, fin):
        # Un solo proceso recorre todo el rango, numero por numero.
        # Esta version es la linea base para comparar.
        return buscar_primos_en_rango(inicio, fin)


# ---------------------------------------------------------------------------
# Estrategia 2: version paralela
# ---------------------------------------------------------------------------

def buscar_en_bloque(bloque):
    # Funcion que ejecuta cada proceso trabajador.
    # Pool.map solo pasa UN argumento a la funcion, por eso el bloque
    # llega como una tupla (inicio, fin) y aqui se separa.
    inicio, fin = bloque
    return buscar_primos_en_rango(inicio, fin)


class BuscadorParalelo(BuscadorPrimos):

    def __init__(self, num_procesos):
        self.num_procesos = num_procesos
        self.nombre = "Paralelo (" + str(num_procesos) + " procesos)"

    def dividir_en_bloques(self, inicio, fin):
        # Divide el rango en varios bloques pequeños.
        #
        # ¿Por que no un solo bloque por proceso?
        # Revisar un numero grande toma mas tiempo que revisar uno pequeño
        # (hay mas divisores que probar). Si al ultimo proceso le tocan los
        # numeros mas grandes, terminaria de ultimo y los demas quedarian
        # esperando sin trabajo.
        #
        # Con bloques mas pequeños (4 por proceso), cuando un proceso termina
        # un bloque toma el siguiente disponible, y la carga de trabajo
        # queda mas equilibrada.
        num_bloques = self.num_procesos * 4
        total = fin - inicio + 1
        tamano = max(1, total // num_bloques)

        bloques = []
        actual = inicio
        while actual <= fin:
            fin_bloque = min(actual + tamano - 1, fin)
            bloques.append((actual, fin_bloque))
            actual = fin_bloque + 1
        return bloques

    def buscar(self, inicio, fin):
        bloques = self.dividir_en_bloques(inicio, fin)

        # Pool crea un grupo de procesos trabajadores. El sistema operativo
        # se encarga de repartir esos procesos entre los nucleos del procesador.
        #
        # pool.map reparte los bloques entre los procesos y espera a que
        # todos terminen. Devuelve una lista de listas (los primos de cada
        # bloque) en el mismo orden de los bloques.
        with Pool(processes=self.num_procesos) as pool:
            resultados = pool.map(buscar_en_bloque, bloques)

        # Se unen todas las listas en una sola
        primos = []
        for lista in resultados:
            primos.extend(lista)
        return primos


# ---------------------------------------------------------------------------
# Medicion del tiempo
# ---------------------------------------------------------------------------

def medir_tiempo(buscador, inicio, fin):
    # Mide cuanto tarda cualquier buscador en encontrar los primos
    t_inicio = time.perf_counter()
    primos = buscador.buscar(inicio, fin)
    t_fin = time.perf_counter()
    return primos, t_fin - t_inicio
