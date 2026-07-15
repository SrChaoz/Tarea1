import multiprocessing
import threading
import time

# Variable Global
contador = 0

def incrementar_con_hilo():
    global contador
    for _ in range(100000):
        contador += 1
    print(f"Hilo - Contador final: {contador}")

def ejecutar_hilos():
    global contador
    contador = 0 # Reiniciar
    
    inicio_hilos = time.time()##
    
    t1 = threading.Thread(target=incrementar_con_hilo)
    t2 = threading.Thread(target=incrementar_con_hilo)
    
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    
    fin_hilos = time.time()##
    tiempo_total_hilos = fin_hilos - inicio_hilos
    
    print(f"\nResultado de HILOS (Compartido): {contador} (¡Error de Concurrencia!)")
    print(f"Tiempo tomado por HILOS: {tiempo_total_hilos:.6f} segundos")

# ---

def incrementar_con_proceso(contador_local):
    for _ in range(100000):
        contador_local += 1
    return contador_local

def ejecutar_procesos():
    global contador
    contador = 0
    
    inicio_procesos = time.time()##
    
    p1 = multiprocessing.Process(target=incrementar_con_proceso, args=(contador,))
    p2 = multiprocessing.Process(target=incrementar_con_proceso, args=(contador,))
    
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    
    fin_procesos = time.time()##
    tiempo_total_procesos = fin_procesos - inicio_procesos
    
    print(f"\nResultado de PROCESOS (Aislado): {contador} (La variable original NO cambió)")
    print(f"Nota: Cada proceso trabajó en su propia copia de 'contador'.")
    print(f"Tiempo tomado por PROCESOS: {tiempo_total_procesos:.6f} segundos")

if __name__ == '__main__':
    ejecutar_hilos()
    ejecutar_procesos()