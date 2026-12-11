# primos.py
#
# Funciones basicas del proyecto:
#   - es_primo(n): indica si un numero es primo.
#   - buscar_primos_en_rango(inicio, fin): devuelve todos los primos de un rango.
#
# Ambas versiones (secuencial y paralela) usan estas mismas funciones.
# Asi las dos hacen exactamente el mismo trabajo y la comparacion de
# tiempos es justa.

import math


def es_primo(n):
    # El 0 y el 1 no son primos
    if n < 2:
        return False

    # El 2 es el unico primo que es par
    if n == 2:
        return True

    # Cualquier otro numero par no es primo
    if n % 2 == 0:
        return False

    # Basta con probar divisores hasta la raiz cuadrada de n.
    # Ejemplo: para 101 la raiz es 10.04, entonces se prueban 3, 5, 7 y 9.
    # Si n tuviera un divisor mayor que su raiz, tambien tendria uno menor,
    # y ese ya se habria encontrado antes.
    limite = math.isqrt(n)

    # Se avanza de 2 en 2 para probar solo divisores impares (3, 5, 7, 9...)
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False

    return True


def buscar_primos_en_rango(inicio, fin):
    # Revisa uno por uno los numeros entre inicio y fin (incluido fin)
    # y guarda en una lista los que son primos.
    primos = []
    for numero in range(inicio, fin + 1):
        if es_primo(numero):
            primos.append(numero)
    return primos
