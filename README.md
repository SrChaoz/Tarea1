# Práctica de Laboratorio: Procesos vs. Hilos

## Qué incluye este repositorio

Este repositorio reúne los programas de la práctica de concurrencia en Python.

- [hilosLocks.py](hilosLocks.py) demuestra el uso de cerrojos para evitar errores al compartir una cuenta entre varios hilos.
- [escenario1_procesos_vs_hilos.py](escenario1_procesos_vs_hilos.py) compara procesos e hilos al modificar una variable global.
- [escenario2_io_bound.py](escenario2_io_bound.py) muestra por qué los hilos funcionan bien en tareas de espera.
- [escenario3_cpu_bound.py](escenario3_cpu_bound.py) compara hilos y procesos en una tarea pesada para el procesador.
- [barra_progreso_concurrente.py](barra_progreso_concurrente.py) muestra una barra que avanza mientras varias tareas se ejecutan al mismo tiempo.

## Objetivo de la práctica

El objetivo es entender la diferencia entre procesos e hilos, ver cuándo conviene usar cada uno y observar cómo cambia el rendimiento según el tipo de tarea.

## Explicación de cada programa

### Simulador de cajeros automáticos

El archivo [hilosLocks.py](hilosLocks.py) simula varios clientes que retiran dinero de una cuenta compartida. Sin cerrojo, dos hilos podrían modificar el saldo al mismo tiempo y causar un resultado incorrecto. Con cerrojo, cada retiro se hace de forma ordenada.

### Escenario 1

El archivo [escenario1_procesos_vs_hilos.py](escenario1_procesos_vs_hilos.py) intenta modificar una variable global con hilos y con procesos. Con hilos, la variable se comparte. Con procesos, cada uno trabaja con su propia copia.

### Escenario 2

El archivo [escenario2_io_bound.py](escenario2_io_bound.py) simula tareas de espera usando hilos. El resultado esperado es que varias tareas terminen casi al mismo tiempo, porque mientras una espera, otra puede seguir avanzando.

### Escenario 3

El archivo [escenario3_cpu_bound.py](escenario3_cpu_bound.py) realiza un cálculo repetido con hilos y con procesos. La comparación sirve para ver que, en tareas pesadas para el procesador, los procesos suelen rendir mejor que los hilos en Python.

### Barra de progreso

El archivo [barra_progreso_concurrente.py](barra_progreso_concurrente.py) ejecuta varias tareas en procesos y muestra una barra que avanza en tiempo real. Cada vez que una unidad de trabajo termina, la barra se actualiza hasta llegar al 100 por ciento.

## Cómo ejecutar

Usa Python 3.7 o superior desde la carpeta del proyecto.

```bash
python3 hilosLocks.py
python3 escenario1_procesos_vs_hilos.py
python3 escenario2_io_bound.py
python3 escenario3_cpu_bound.py
python3 barra_progreso_concurrente.py
```

## Resultados esperados

- En el simulador de cajeros, el saldo final debe mantenerse correcto cuando se usa cerrojo.
- En el escenario 1, los hilos comparten la variable y los procesos no la alteran de la misma forma.
- En el escenario 2, el tiempo total debe ser cercano al tiempo de una sola espera, no a la suma de todas.
- En el escenario 3, los procesos deben mostrar una ventaja clara frente a los hilos en la tarea pesada.
- En la barra de progreso, el avance debe verse en pantalla mientras las tareas siguen ejecutándose.

## Respuestas de reflexión

### Procesos e hilos

Los procesos aíslan la memoria. Los hilos comparten el mismo espacio de trabajo dentro del programa. Por eso un proceso no modifica igual una variable global, mientras que los hilos sí pueden hacerlo.

### Condiciones de carrera

Una condición de carrera aparece cuando dos hilos intentan cambiar el mismo dato al mismo tiempo. El cerrojo evita ese problema porque deja pasar a uno por vez.

### Tareas de espera

Cuando una tarea pasa mucho tiempo esperando, los hilos son una buena opción porque otra tarea puede avanzar mientras tanto.

### Tareas pesadas para el procesador

Cuando el trabajo usa mucho la capacidad del procesador, los procesos suelen rendir mejor que los hilos en Python.

### Barra de progreso

La barra sirve para ver el avance en vivo. También ayuda a saber que el programa sigue trabajando y cuánto falta para terminar.
