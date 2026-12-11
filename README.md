# Búsqueda de números primos en paralelo

Trabajo final de Sistemas Operativos.

**Integrantes:**
- David Felipe Tovar Zurita
- Jhon Alejandro Garcia Pareja

## Descripción

El programa encuentra todos los números primos entre 1 y un número N (por ejemplo, 5.000.000) de dos formas:

- **Secuencial:** un solo proceso revisa los números uno por uno.
- **Paralela:** el rango se divide en bloques y varios procesos los revisan al mismo tiempo, cada uno en un núcleo del procesador. Al final se unen los primos encontrados por cada proceso.

El objetivo es comparar los tiempos de ambas versiones y evaluar si la versión paralela mejora el rendimiento.

## Métricas

| Métrica | Descripción |
|---|---|
| Tiempo secuencial | Tiempo que tarda un solo proceso. Es la línea base. |
| Tiempo paralelo | Tiempo que tardan 2, 4 u 8 procesos trabajando al mismo tiempo. |
| Speedup | Tiempo secuencial ÷ tiempo paralelo. Indica cuántas veces más rápida es la versión paralela. |
| Eficiencia | Speedup ÷ número de procesos. Un 100 % significa que cada proceso se aprovecha por completo. |

## Patrón de diseño: Strategy

La versión secuencial y la paralela son dos clases (`BuscadorSecuencial` y `BuscadorParalelo`) con el mismo método `buscar()`, así que se pueden intercambiar sin cambiar el resto del programa.

## Estructura del proyecto

| Archivo | Contenido |
|---|---|
| `primos.py` | Función que verifica si un número es primo y función que busca primos en un rango. |
| `buscadores.py` | Clases del patrón Strategy (secuencial y paralela) y función para medir el tiempo. |
| `main.py` | Demostración: ejecuta ambas versiones y muestra la comparación. |
| `experimento.py` | Mediciones completas con 1, 2, 4 y 8 procesos (3 repeticiones cada una). |
| `graficas.py` | Generación de gráficas a partir de los resultados. |
| `resultados/` | Carpeta donde se guardan el CSV y las gráficas del experimento. |

## Instalación

### 1. Python

Se requiere Python 3.8 o superior. Para verificar la versión instalada:

```bash
python3 --version
```

Si no está instalado, se puede descargar desde https://www.python.org/downloads/ (en Windows se debe marcar la opción **"Add Python to PATH"** durante la instalación).

### 2. Entorno virtual y dependencias

Dentro de la carpeta del proyecto:

**Mac / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

La única librería externa es `matplotlib`, usada para las gráficas. El módulo `multiprocessing` ya viene incluido en Python.

## Uso

### Demostración

```bash
python main.py
```

Por defecto busca hasta 2.000.000 con 4 procesos. El rango y la cantidad de procesos se pueden cambiar:

```bash
python main.py 5000000 8
```

Ejemplo de salida:

```
[1] Secuencial (1 proceso) ...
    Primos encontrados: 148.933
    Tiempo: ...

[2] Paralelo (4 procesos) ...
    Primos encontrados: 148.933
    Tiempo: ...

Speedup:     ...
Eficiencia:  ...
Resultados:  iguales en las dos versiones
```

El programa también verifica que ambas versiones encuentren exactamente los mismos primos.

### Experimento completo

```bash
python experimento.py
```

Busca hasta 5.000.000 con 1 (secuencial), 2, 4 y 8 procesos. Cada prueba se repite 3 veces y se toma el promedio. La ejecución tarda algunos minutos.

Archivos generados en `resultados/`:
- `resultados.csv`: tabla con tiempos, speedup y eficiencia.
- `grafica_tiempos.png`: tiempo según la cantidad de procesos.
- `grafica_speedup.png`: speedup obtenido comparado con el ideal.

Se recomienda cerrar otros programas antes de ejecutar el experimento. Si el equipo está ocupado, los procesos compiten por los núcleos y los tiempos empeoran.

## Consideraciones técnicas

- **Procesos en lugar de hilos:** en Python, los hilos no ejecutan cálculos en paralelo debido al GIL (Global Interpreter Lock). Por eso se usa `multiprocessing`, que crea procesos independientes, cada uno con su propia memoria, y el sistema operativo los distribuye entre los núcleos.
- **Costo de crear procesos:** con rangos pequeños (por ejemplo, hasta 300.000) la versión paralela es más lenta que la secuencial, porque crear los procesos toma más tiempo que la búsqueda. La ventaja aparece cuando hay suficiente trabajo.
- **Balanceo de carga:** revisar números grandes cuesta más que revisar números pequeños. Si cada proceso recibiera un solo bloque, el que tenga los números más grandes terminaría de último mientras los demás esperan. Por eso el rango se divide en más bloques (4 por proceso) y cada proceso toma el siguiente bloque disponible al terminar.
- **`if __name__ == "__main__":`** es obligatorio con `multiprocessing` en Mac y Windows. Sin esta línea, cada proceso nuevo volvería a ejecutar el programa y crearía más procesos sin fin.
- **Speedup ideal:** con 8 procesos no se obtiene un programa 8 veces más rápido, por el tiempo de crear procesos, repartir el trabajo y unir los resultados. Además, muchos procesadores combinan núcleos de rendimiento y núcleos de eficiencia, que no rinden igual.
