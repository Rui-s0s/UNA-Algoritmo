'''
Leer un vector de N componentes numéricos, tanto positivos como negativos. Luego, imprimir la mayor suma posible de elementos contiguos del vector.
    Ejemplo: dado = { 10 , 5, 6, -7 }    
        Se debe probar      10+5    = 15      
                            10+5+6   = 21  (Se debe imprimir 21)      
                            10+5+6-7  = 14      
                            5+6   = 11       
                            5+6-7   = 4      
                            6-7   = -1 
Observaciones: 
a) N puede ser como máximo 100. 
b) Se debe leer N antes del proceso. 
c) La lectura de los elementos debe quedar en una subrutina
'''

# Funcion para leer los elementos como pide el ejercicio
def leer_vector(n):
    # Inicializamos lista vacia
    vec = []
    print(f"Ingrese los {n} elementos del vector:")
    # Pedimos "n" veces que ingrese valores y los agregamos a la lista
    for i in range(n):
        valor = int(input(f"Elemento {i+1}: "))
        vec.append(valor)
    
    # Devolvemos el vector creado
    return vec

# Funcion para sumar los elementos, pidiendo la lista como argumento
def calcular_mayor_suma_contigua(vec):    
    # Inicializamos con el primer elemento para contemplar casos donde todos sean negativos
    mayor_suma = vec[0]
    
    # Probamos todas las combinaciones de elementos contiguos
    for i in range(n):
        suma_actual = 0
        # Con el primer bucle for iteramos por un elemento del vector, con el segundo for iteramos para buscar los elementos que se encuentran a la derecha de ese elemento
        for j in range(i, n):
            # Prueba sumarle los elementos siguientes y si es una suma mayor a la anterior se considera como mayor suma
            suma_actual += vec[j]
            if suma_actual > mayor_suma:
                mayor_suma = suma_actual
    
    # Devolvemos la mayor suma encontrada
    return mayor_suma

# Pedimos el tamanyo de la lista y verificamos que sea positivo
n = int(input("Ingrese el tamaño del vector (N <= 100): "))
while n <= 0 or n > 100:
    n = int(input("Error. Ingrese un tamaño válido (1-100): "))

# Llamamos a la funcion para crear la lista que va pidiendo los elementos de esta y la funcion para encontrar la mayor suma
vector = leer_vector(n)
resultado = calcular_mayor_suma_contigua(vector)

print(f"La mayor suma posible de elementos contiguos es: {resultado}")