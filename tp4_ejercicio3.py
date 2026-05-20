'''
Leer los elementos de un vector A de tamaño N (leer N al principio). Hacer que los elementos de A queden ordenados de la siguiente manera:  
El menor elemento colocarlo en la posición 0 del vector, el menor de los restantes N-1 elementos colocarlo en la posición N-1, el menor de los restantes N-2 elementos colocarlo en la posición 1, el menor de los restantes N-3 elementos colocarlo en la posición N-2 y así sucesivamente.
Al momento de la lectura, validar que los elementos leídos sean siempre distintos.  
    Ejemplo: A = {12, 3, 4, 5, -1, 20 }  
    Debe quedar A =  { -1, 4, 12, 20, 5, 3 }  
NO se puede usar ningún vector/lista auxiliar
'''

# Pedimos el tamanyo de la lista y verificamos que sea mayor que 0
n = int(input("Ingrese el tamaño del vector (N): "))
while n <= 0:
    n = int(input("Error. Ingrese un valor positivo para N: "))

# Inicializamos A como lista vacia que vamos a llenar con "n" elementos
A = []
print(f"Ingrese {n} elementos distintos:")
for i in range(n):
    while True:
        valor = int(input(f"Elemento {i+1}: "))
        # Validar si ya existe como en el ejercicio1
        existe = False
        for j in range(len(A)):
            if A[j] == valor:
                existe = True
                break
        
        if not existe:
            A.append(valor)
            break
        else:
            print("Error: El elemento ya fue ingresado. Ingrese uno distinto.")

# Inicializamos los indices para ordenar intercaladamente izquierda y derecha, siendo inicialmente el inicio y final de la lista
izq = 0
der = n - 1
poner_en_izq = True

# Iteramos por el tamanyo de la lista
for i in range(n):
    # El menor indice empieza siendo el de la izquierda
    indice_min = izq
    # Itera desde ese indice hasta el extremo por derecha para encontrar el menor
    for k in range(izq, der + 1):
        if A[k] < A[indice_min]:
            indice_min = k
    
    # Si es que tiene que poner los valores a la izquierda
    if poner_en_izq:
        # Intercambia el valor minimo encontrado en la posicion "indice_min" con el valor en la posicion "izq"
        A[izq], A[indice_min] = A[indice_min], A[izq]
        izq += 1 # Dejamos de explorar este extremo izquierdo y vamos al siguiente
    
    # Si es que tiene que poner los valores a la derecha
    else:
        # Intercambia el valor minimo encontrado en la posicion "indice_min" con el valor en la posicion "der"
        A[der], A[indice_min] = A[indice_min], A[der]
        der -= 1 # Dejamos de explorar este extremo derecho y vamos al siguiente
        
    # Alterna la posicion, si es True cambia a False, si es False cambia a True
    poner_en_izq = not poner_en_izq

# Imprimimos el resultado
print("\nVector reordenado según el patrón:")
print(A)