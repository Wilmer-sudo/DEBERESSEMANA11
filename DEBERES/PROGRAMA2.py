# Programa 2: Ordenación de Arreglo Multidimensional

# Definimos una matriz 3x3
matriz = [
    [4, 7, 1],
    [9, 5, 3],
    [8, 2, 6]
]

def bubble_sort(fila):
    n = len(fila)
    for i in range(n-1):
        for j in range(n-1-i):
            if fila[j] > fila[j+1]:
                fila[j], fila[j+1] = fila[j+1], fila[j]
    return fila

# Mostrar matriz original
print("Matriz original:")
for fila in matriz:
    print(fila)

# Elegimos la fila que queremos ordenar (ejemplo: fila 1 = segunda fila)
fila_a_ordenar = 1
matriz[fila_a_ordenar] = bubble_sort(matriz[fila_a_ordenar])

# Mostrar matriz ordenada
print("\nMatriz con la fila ordenada:")
for fila in matriz:
    print(fila)
