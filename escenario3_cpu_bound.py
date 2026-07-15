import math
import multiprocessing
import threading
import time


def tarea_cpu(n):
    _ = [math.sqrt(i) for i in range(n)]


if __name__ == '__main__':
    n_iteraciones = 10_000_000

    inicio_hilos = time.perf_counter()

    t1 = threading.Thread(target=tarea_cpu, args=(n_iteraciones,))
    t2 = threading.Thread(target=tarea_cpu, args=(n_iteraciones,))

    t1.start()
    t2.start()
    t1.join()
    t2.join()

    fin_hilos = time.perf_counter()

    inicio_proc = time.perf_counter()

    p1 = multiprocessing.Process(target=tarea_cpu, args=(n_iteraciones,))
    p2 = multiprocessing.Process(target=tarea_cpu, args=(n_iteraciones,))

    p1.start()
    p2.start()
    p1.join()
    p2.join()

    fin_proc = time.perf_counter()

    print(f"\nTiempo HILOS (CPU-Bound): {fin_hilos - inicio_hilos:.2f} segundos")
    print(f"Tiempo PROCESOS (CPU-Bound): {fin_proc - inicio_proc:.2f} segundos")