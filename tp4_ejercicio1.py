'''
Encontrar los M elementos de mayor valor de un vector de N elementos distintos. Cada elemento debe generarse aleatoriamente entre 0 y 1000000. Verificar que el elemento generado NO se encuentre en el vector, en caso de que se encuentre, volver a generarlo. Además, debe imprimir en qué posición fueron generados estos cinco elementos. La generación de los elementos aleatorios debe quedar en una subrutina que reciba la cantidad y retorne el vector de números generados aleatoriamente, de acuerdo con las indicaciones. Debe leer N y M antes del proceso. Verificar que M < N
'''
# Modulo random es importado para general numeros aleatorios
import random

# Funcion que genera una lista con "n" numeros distintos
def generar_aleatorios(n):
    # Inicializamos la lista vacia y vamos iterando "n" veces
    vec = []
    for i in range(n):
        # En este paso verificamos si el numero aleatorio creado se encuentra ya en la lista
        while True:
            numero = random.randint(0, 1000000)
            # Asumimos que NO existe
            existe = False
            # Iteramos por la lista para buscar si en alguno de sus indices hay un elemento que sea igual al que queremos usar
            for j in range(len(vec)):
                # Si lo encuentra rompemos el bucle y volvemos a crear otro
                if vec[j] == numero:
                    existe = True
                    break
            
            # Si es que existe se mantuvo en falso quiere decir que no se encontro un elemento igual entonces lo agregamos
            if not existe:
                vec.append(numero)
                break
    # Una vez se cree la lista de "n" elementos la retornamos para ser usada
    return vec

# Lectura de N y M
n = int(input("Ingrese la cantidad total de elementos (N): "))
m = int(input("Ingrese la cantidad de elementos de mayor valor a buscar (M): "))

# Verificamos que M < N y pedimos hasta que se cumpla la condicion
while m >= n or m <= 0 or n <= 0:
    print("Error: Debe cumplirse que 0 < M < N.")
    n = int(input("Ingrese la cantidad total de elementos (N): "))
    m = int(input("Ingrese la cantidad de elementos de mayor valor a buscar (M): "))

# Generación del vector
vector_original = generar_aleatorios(n)

print(f"\nLos {m} elementos de mayor valor son:")

# Este va a ser el limite superior inicial y como los numeros van hasta 1000000 con 1000000 + 1 este valor siempre va a ser mayor
ultimo_maximo = 1000001 

print(f"Vector original: {vector_original}")

# Iteramos por la cantidad de elementos de mayor valor a buscar
for _ in range(m):
    # Inicializamos el valor maximo inicial como -1 para que en la primera iteracion cualquier numero sea mayor que este
    max_val = -1
    pos_max = -1
    
    # Buscar el máximo actual que sea menor que el máximo de la vuelta anterior recorriendo por la cantidad de elementos que tiene la lista
    for i in range(n):
        # En la primera iteracion cualquier valor sera mayor que -1 y cualquier valor sera menor que 1000001 entonces toma el primer valor como mayor
        # en las siguientes iteraciones esta comparacion encontrara el mayor real
        if vector_original[i] > max_val and vector_original[i] < ultimo_maximo:
            max_val = vector_original[i]
            pos_max = i
            
    # Imprimir el valor y su posición original
    print(f"Valor: {max_val} - Posición original: {pos_max}")
    
    # El máximo que acabamos de encontrar se convierte en el techo para la siguiente vuelta
    ultimo_maximo = max_val