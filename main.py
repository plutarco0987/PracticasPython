import random
import sys
from pathlib import Path
import threading
import time


def ejercicio1():    
    numero = input("Ingrese un número: ")
    try: 
        numero = float(numero)
        if numero % 2 == 0:
            print("El número es par.")
        else:
            print("El número es impar.")
    except ValueError:
        print("Error: Debe ingresar un número válido.")
def ejercicio2(lista):
    x=0
    for i in range(len(lista)):        
        x += lista[i]
    return x
def ejercicio3(numero):    
    if not isinstance(numero, int):
        raise TypeError("El número debe ser un entero")
    if numero < 0:
        raise ValueError("El número debe ser no negativo")

    resultado = 1
    for i in range(2, numero + 1):
        resultado *= i
    return resultado
def ejercicio4(palabra):
    i=0
    for char in palabra:
        if char.lower()=="a" or char.lower()=="e" or char.lower()=="i" or char.lower()=="o" or char.lower()=="u":
            i+=1
    return i
#metodo para enviar una lista y eliminar diplicados
def ejercicio5(lista):   
    seen = set()
    resultado = []
    for item in lista:
        if item not in seen:
            resultado.append(item)
            seen.add(item)
    return resultado
def ejercicio6(name):
    s = ""
    for char in name[::-1]:
        s += char
    
    if s.lower().replace(" ", "") == name.lower().replace(" ", ""):
        return True
    else:
        return False

def ejercicio7(diccionario):   
    promedio= sum(diccionario.values()) / len(diccionario)
    masAlto= max(diccionario.values())
    masBajo= min(diccionario.values())
    print("El promedio es:", promedio)
    print("El valor más alto es:", masAlto)
    print("El valor más bajo es:", masBajo)
def ejercicio8(fileName):   
    p = Path(fileName)
    if not p.exists():
        print(f"Error: El archivo '{p}' no se encontró.")
        return
    if not p.is_file():
        print(f"Error: '{p}' no es un archivo regular.")
        return

    try:
        with p.open("r", encoding="utf-8-sig") as f:
            contenido = f.read()
            print(contenido)
    except UnicodeDecodeError:
        print(f"Error: no se pudo decodificar '{p}' como utf-8. Prueba otro encoding.")
    except PermissionError:
        print(f"Error: permiso denegado para leer '{p}'.")
    except Exception as e:
        print(f"Error leyendo el archivo '{p}':", e)

def tarea_simple():
    print("➡️ Iniciando tarea simple...")
    time.sleep(2)
    print("✅ Tarea simple completada.")

def ejecutar_hilo_simple():
    print("🧵 Ejecutando hilo simple...")
    hilo = threading.Thread(target=tarea_simple)
    hilo.start()
    hilo.join()  # Espera a que termine antes de continuar
    print("🔚 Hilo simple finalizado.\n")


def multi_hilos():
    print("\n=== EJEMPLO: MULTIHILOS ===")
    hilos = []
    for i in range(3):  # Crear 3 hilos
        hilo = threading.Thread(target=tarea, args=(f"Tarea {i+1}", i + 1))
        hilos.append(hilo)
        hilo.start()
    
    # Esperar a que todos terminen
    for hilo in hilos:
        hilo.join()

    print("Todos los hilos han terminado.\n")


# 👉 Semáforo que permite solo 2 hilos activos a la vez
semaforo = threading.Semaphore(2)

def tarea_con_semaforo(nombre):
    print(f"{nombre} esperando turno...")
    with semaforo:  # Solo 2 hilos pueden estar aquí a la vez
        print(f"{nombre} entra a la sección crítica 🚀")
        tiempo_trabajo = random.randint(2, 4)
        time.sleep(tiempo_trabajo)
        print(f"{nombre} termina su trabajo en {tiempo_trabajo} segundos ✅")

def ejemplo_con_semaforo():
    print("\n=== EJEMPLO: SEMÁFORO EN MULTIHILOS ===")
    hilos = []

    # Creamos 5 tareas (más de las permitidas por el semáforo)
    for i in range(5):
        hilo = threading.Thread(target=tarea_con_semaforo, args=(f"Tarea {i+1}",))
        hilos.append(hilo)
        hilo.start()

    # Esperamos a que todos los hilos terminen
    for hilo in hilos:
        hilo.join()

    print("✅ Todas las tareas han terminado con control de concurrencia.\n")
    

def main():
    # ejercicio1()
    #resultado = ejercicio2([1, 2, 3, 4, 5])
    #print("La suma de la lista es:", resultado)
    # Demostración de ejercicio3 (factorial)
    # try:
    #     n = 3
    #     print(f"El factorial de {n} es:", ejercicio3(n))
    # except Exception as e:
    #     print("Error al calcular factorial:", e)
    #print(ejercicio5([1, 2, 2, 3, 4, 4, 5]))
    #print(ejercicio6("radar"))
    #print(ejercicio6("hola"))
    #print(ejercicio6("Anita lava la tina"))
    #ejercicio7({"Alice": 85, "Bob": 92, "Charlie": 78, "Diana": 90})
    # Leer usando el path relativo (archivo en la misma carpeta de ejecución)
    ejercicio8("ejemplo.txt")

    # Leer usando la ruta absoluta que indicaste (Windows)
    ruta_absoluta = r"C:\Users\Plutarco.Moya\source\PythonProject\PracticasPython\ejemplo.txt"
    ejercicio8(ruta_absoluta)

if __name__ == "__main__":
	main()



