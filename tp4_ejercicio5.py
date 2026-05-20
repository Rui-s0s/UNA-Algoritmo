'''
Dado dos vectores numéricos A y B ambos de tamaño M imprimir: 
a) Los elementos comunes de A y B. 
b) Los elementos que están en A y no en B 
c) Los elementos que están en B y no en A 
d) Los elementos de A y B, en orden, sin repetirse.  
Ejemplo  A = {1,2,3,4}  B = {3,4,5,6} 
a) {3,4} 
b) {1,2} 
c) {5,6} 
d) {1,2,3,4,5,6}  
Observaciones: 
• No debe usarse ningún vector o lista auxiliar (en la subrutina) 
• M debe leerse al principio y, como máximo, es de 100. 
• Deben leerse los componentes A y B. Desarrollar una subrutina para leer los elementos de un vector. 
• Para cada ítem solicitado (a-d), debe desarrollar una subrutina separada que reciba los vectores A y B
'''

# Funcion para crear una lista de acuerdo a un tamanyo que definimos
def leer_vector(nombre, m):
    vec = []
    print(f"Ingrese los elementos del vector {nombre}:")
    for i in range(m):
        valor = int(input(f"{nombre}[{i}]: "))
        vec.append(valor)
    return vec

# Funcion para leer los elementos de ambas listas y encontrar los comunes
def mostrar_comunes(A, B):
    print("a) Elementos comunes:", end=" ")
    # Iteramos por el tamanyo de la primera lista
    for i in range(len(A)):
        # Asumimos que no hay ningun elemnto comun
        en_B = False
        # Iteramos por la segunda lista, por cada elemento de una lista verificamos toda la otra lista para encontrar comunes
        for j in range(len(B)):
            # Si los encontramos rompemos el bucle y marcamos como encontrado
            if A[i] == B[j]:
                en_B = True
                break
        
        # Si es que un valor fue encontrado 
        if en_B:
            # Evitar duplicados suponiendo que hay repetidos en una lista y que ya pasamos por ese numero
            # asumimos que ese numero no fue procesado todavia
            repetido = False
            # Iteramoos todos los elementos hasta el indice en que estamos
            for k in range(i):
                # Si se encontro un elemento igual significa que es repetido
                if A[k] == A[i]:
                    repetido = True
                    break
            
            # Si es que repetido se mantuvo en falso significa que no se encontraron repetidos e imprimimos en la misma linea el numero
            if not repetido:
                print(A[i], end=" ")
    print()


# Funcion para leer los elementos de ambas listas para verificar los encontrados exclusivamente en A
def mostrar_solo_A(A, B):
    print("b) Elementos en A y no en B:", end=" ")
    # Iteramos por el tamanyo de la primera lista
    for i in range(len(A)):
        # Asumimos que no hay ningun elemnto comun
        en_B = False
        # Iteramos por la segunda lista, por cada elemento de una lista verificamos toda la otra lista para encontrar comunes
        for j in range(len(B)):
            # Si los encontramos rompemos el bucle y marcamos como encontrado
            if A[i] == B[j]:
                en_B = True
                break
        
        # Si es que un valor NO fue encontrado 
        if not en_B:
            # Evitar duplicados...
            ya_procesado = False
            for k in range(i):
                if A[k] == A[i]:
                    ya_procesado = True
                    break
            
            if not ya_procesado:
                print(A[i], end=" ")
    print()


# Funcion para leer los elementos de ambas listas para verificar los encontrados exclusivamente en B usando la misma logica que mostrar_solo_A
def mostrar_solo_B(A, B):
    print("c) Elementos en B y no en A:", end=" ")
    for i in range(len(B)):
        en_A = False
        for j in range(len(A)):
            if B[i] == A[j]:
                en_A = True
                break
        
        if not en_A:
            # Evitar duplicados
            ya_procesado = False
            for k in range(i):
                if B[k] == B[i]:
                    ya_procesado = True
                    break
            
            if not ya_procesado:
                print(B[i], end=" ")
    print()


# Funcion para leer los elementos de ambas listas y ordenarlos
def mostrar_union_ordenada(A, B):
    print("d) Elementos de A y B, en orden, sin repetirse:", end=" ")
    
    # minimo encontrado inicia en falso para que tome el primer valor sin importar que tan pequenyo o grande sea y lo considere como primer minimo tentativo
    minimo_encontrado = False
    min_val = 0
    
    # Iteramos por todos los elementos de la primera lista
    for x in A:
        # minimo_encontrado empieza en false entonces toma el primer valor, posteriormente considera si el valor de la lista es menor y sobreescribe el minimo valor encontrado con ese
        if not minimo_encontrado or x < min_val:
            min_val = x
            minimo_encontrado = True
    
    # Iteramos por la segunda lista para buscar un valor que sea inferior al que encontramos en la primera lista
    for x in B:
        if x < min_val:
            min_val = x
            

    # Imprimir el primer minimo y buscar sucesivamente el siguiente minimo mayor al actual
    print(min_val, end=" ")
    ultimo_impreso = min_val
    
    # Bucle infinito para recorrer infinitamente hasta que encuentre todos los elementos y los ordene
    while True:
        proximo_min = 0
        encontrado_proximo = False
        
        # Iteramos en A buscando el menor valor que sea mayor al ultimo mostrado
        for x in A:
            if x > ultimo_impreso:
                # encontrado_proximo empieza en false entonces toma el primer valor y cambia encontrado_proximo a true, posteriormente considera si el valor de la lista es menor y sobreescribe el minimo valor encontrado con ese
                if not encontrado_proximo or x < proximo_min:
                    proximo_min = x
                    encontrado_proximo = True
        
        # Iteramos en B buscando el menor valor que sea mayor al ultimo mostrado
        for x in B:
            if x > ultimo_impreso:
                # Buscamos si hay un valor menor en B que sea menor al encontrado en A
                if not encontrado_proximo or x < proximo_min:
                    proximo_min = x
                    encontrado_proximo = True
        
        # Una vez no haya ningun elemento que sea mayor al ultimo mostrado quiere decir que ambas listas no tienen elementos y rompemos el bucle
        if not encontrado_proximo:
            break
            
        print(proximo_min, end=" ")
        ultimo_impreso = proximo_min
    print()

# Pedimos el tamanyo de la lista y verificamos que tenga numeros entre 1 al 100
m = int(input("Ingrese el tamaño de los vectores (M <= 100): "))
while m <+ 0 or m > 100:
    m = int(input("Error. Ingrese un tamaño válido (1-100): "))

# Pedimos los valores para cada elemento en cada lista
vec_a = leer_vector("A", m)
vec_b = leer_vector("B", m)

# Mostramos los elementos comunes, no comunes y ordenados llamando las funciones
mostrar_comunes(vec_a, vec_b)
mostrar_solo_A(vec_a, vec_b)
mostrar_solo_B(vec_a, vec_b)
mostrar_union_ordenada(vec_a, vec_b)