# Practica 1 - Medicion empirica de complejidad
# Analisis de Algoritmos
# Codigo base de ejemplo
# Lenguaje: Python 3
# Trabajo de Rodrigo Sanchez Rivera

#El import funciona como el include de c, en la cual podemos usar librerias para los códigos, que tambien se puedes integrar en la terminal, pero todavia no se
import time
import random

#define, son las funciones en phyton, 
def recorrido_simple(lista):
    total = 0          
    for x in lista:  #Por lo que veo el for no se maneja en una linea, sino con el espaciado, la la cual en la primera es la variable
        total += x   #En la segunda linea es la funcion que va hacer en este caso total va a sumar e igualar lo de la variavle x creo
    return total     #Al final retornara el valor resuelto

def doble_ciclo(lista):
    contador = 0
    for i in range(len(lista)):            #por lo que veo phyton te deja poner dos variables en un for anidado
        for j in range(len(lista)):        
            contador += lista[i] * lista[j]    
    return contador
#por lo que entiendo en la lista doble crea una matris de datos del tamaño de los numeros que registramos, haciendo que entre mas grande
#sea el numero mas grande la matris sera
def experimento():
    tamanios = [1, 555, 1234, 5000, 6000, 10000]
    print("Tamano | Recorrido simple (s) | Doble ciclo (s)")
    print("----------------------------------------------")

    for n in tamanios:
        datos = [random.randint(1, 100) for _ in range(n)] #funcion que va a generar datos aleatorios para las listas para cada una de las listas
        #primero con los for de arriva se generaron  una lista sinple y una doble y el tamaño lo determina la variable lista tamanios
        inicio = time.time()  # Variable que nos ayudara a registrar el tiempo que paso en la ejecución
        recorrido_simple(datos)
        t1 = time.time() - inicio

        inicio = time.time()
        doble_ciclo(datos)
        t2 = time.time() - inicio

        print(f"{n:6d} | {t1:20.6f} | {t2:15.6f}")
        # va a ir imprimiendo el numero de las variables, el tiempo de la lsita simple y la lista doble
if __name__ == "__main__":
    experimento()