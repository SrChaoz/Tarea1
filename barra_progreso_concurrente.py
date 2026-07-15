import math
import multiprocessing
import time


def trabajo_parcial(pasos, progreso, cerrojo):
    for paso in range(pasos):
        _ = math.sqrt(paso)
        time.sleep(0.02)
        with cerrojo:
            progreso.value += 1


def dibujar_barra(completado, total, ancho=30):
    porcentaje = completado / total
    llenado = int(ancho * porcentaje)
    barra = "#" * llenado + "-" * (ancho - llenado)
    print(f"\rProgreso: [{barra}] {completado}/{total} {porcentaje * 100:5.1f}%", end="", flush=True)


if __name__ == '__main__':
    procesos_totales = 4
    pasos_por_proceso = 40
    total_de_pasos = procesos_totales * pasos_por_proceso

    progreso = multiprocessing.Value('i', 0)
    cerrojo = multiprocessing.Lock()

    procesos = []
    inicio = time.perf_counter()

    for _ in range(procesos_totales):
        proceso = multiprocessing.Process(target=trabajo_parcial, args=(pasos_por_proceso, progreso, cerrojo))
        proceso.start()
        procesos.append(proceso)

    while True:
        with cerrojo:
            completado = progreso.value

        dibujar_barra(completado, total_de_pasos)

        if completado >= total_de_pasos:
            break

        time.sleep(0.1)

    for proceso in procesos:
        proceso.join()

    fin = time.perf_counter()
    print(f"\nTiempo total: {fin - inicio:.2f} segundos")
