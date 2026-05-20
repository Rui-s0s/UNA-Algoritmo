'''
Leer una serie de números enteros positivos. Se lee un máximo de N números o hasta que el número leído deje de ser positivo. N se lee al principio del proceso. Imprimir la secuencia de números pares más larga en orden de mayor suma de sus elementos (ver el ejemplo para la forma). Si existen varias, imprimir todas.
Ejemplo: Dada la siguiente secuencia { 4, 6, 8, 5, 2, 4, 8, 7, 11, 9, 2, 6, 12}, se imprimiría (entre paréntesis la suma, fijarse que se encuentra ordenado en forma decreciente por la suma de sus elementos )
    2, 6, 12  (20) 
    4, 6, 8   (18) 
    2, 4, 8   (16)  
La lectura de los elementos debe quedar en una subrutina
'''

def leer_numeros(n):
    numeros = []
    print(f"Ingrese hasta {n} números positivos (un no positivo para terminar):")
    for i in range(n):
        num = int(input(f"Número {i+1}: "))
        if num <= 0:
            break
        numeros.append(num)
    return numeros

# Inicio del proceso
n = int(input("Ingrese la cantidad máxima de números (N): "))
while n <= 0:
    n = int(input("Error. Ingrese un valor positivo para N: "))

lista_completa = leer_numeros(n)

# Inicializamos las secuencias de pares y sus sumas
secuencias = []
sumas = []

secuencia_actual = []
suma_actual = 0

# Recorremos la lista y por cada de sus elementos verificamos
for num in lista_completa:
    # Si es par agregamos a la secuencia actual y a la suma actual
    if num % 2 == 0:
        secuencia_actual.append(num)
        suma_actual += num
    
    # Si no es par y la secuencia tiene al menos un elemento ya que inicializamos secuencia_actual como una lista vacia
    else:
        # Agregamos la lista de secuencia actual en la lista de secuencias y la suma que tuvo, asi en el mismo indice se encuentra la misma secuencia y la suma de sus elementos
        if len(secuencia_actual) > 0:
            secuencias.append(secuencia_actual)
            sumas.append(suma_actual)
            # Posteriormente reiniciamos los valores de secuencia actual y de la suma de sus elementos
            secuencia_actual = []
            suma_actual = 0

# Agregar la última si terminó con un par
if len(secuencia_actual) > 0:
    secuencias.append(secuencia_actual)
    sumas.append(suma_actual)

# Listas para filtrar las secuencias mas largas y sus sumas
secuencias_mas_largas = []
sumas_mas_largas = []

# Encontramos la longitud máxima de las secuencias detectadas
max_longitud = 0
for sec in secuencias:
    if len(sec) > max_longitud:
        max_longitud = len(sec)

# Guardamos solo las que tengan la longitud máxima iterando sobre las secuencias
for i in range(len(secuencias)):
    if len(secuencias[i]) == max_longitud:
        secuencias_mas_largas.append(secuencias[i])
        sumas_mas_largas.append(sumas[i])

# Sacamos el tamanyo de la lista que contiene las secuencias mas largas
cantidad_secuencias = len(secuencias_mas_largas)

# Iteramos en ese tamanyo
for i in range(cantidad_secuencias):
    # El mayor indice al principio es el primero
    idx_maximo = i
    # Iteramos empezando desde el siguiente indice hasta el ultimo
    for j in range(i + 1, cantidad_secuencias):
        # Buscamos el mayor valor de sumas y si lo encontramos consideramos la posicion en que se encontraba como indice maximo
        if sumas_mas_largas[j] > sumas_mas_largas[idx_maximo]:
            idx_maximo = j
            
    # Intercambiamos los valores de las listas para reordenarlas usando el indice en que fue encontrado el mayor valor 
    # sumas_mas_largas[i] <--> sumas_mas_largas[idx_maximo]
    sumas_mas_largas[i], sumas_mas_largas[idx_maximo] = sumas_mas_largas[idx_maximo], sumas_mas_largas[i]
    # secuencias_mas_largas[i] <--> secuencias_mas_largas[idx_maximo]
    secuencias_mas_largas[i], secuencias_mas_largas[idx_maximo] = secuencias_mas_largas[idx_maximo], secuencias_mas_largas[i]

# Imprimimos los resultados
print("\nSecuencias de números pares más largas ordenadas por suma:")
# Itera por la cantidad de secuencias encontradas
for i in range(cantidad_secuencias):
    # Extraemos una secuencia
    sec = secuencias_mas_largas[i]
    # Iteramos por esa secuencia e imprimimos el numero que contiene
    for k in range(len(sec)):
        if k == len(sec) - 1:
            print(f"{sec[k]}", end="")  # Quita el espacio extra final si es el ultimo elemento en la secuencia y sigue en la misma linea
        else:
            print(f"{sec[k]}, ", end="")# Agrega una coma y espacio para el siguiente elemento si no es el ultimo y sigue en la misma linea
    print(f" ({sumas_mas_largas[i]})")  # Imprime en la misma linea la suma de elementos en esa secuencia y termina la linea para la siguiente secuencia