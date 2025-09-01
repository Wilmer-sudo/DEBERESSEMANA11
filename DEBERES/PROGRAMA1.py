# Programa 1: Búsqueda en Arreglo Multidimensional

# Definimos una matriz 3x3
matriz = [
    [4, 7, 1],
    [9, 5, 3],
    [8, 2, 6]
]

def buscar_valor(matriz, valor):
    for i in range(len(matriz)):           # Recorremos filas
        for j in range(len(matriz[i])):    # Recorremos columnas
            if matriz[i][j] == valor:
                return (i, j)  # Retorna posición (fila, columna)
    return None

# Valor a buscar
valor_buscado = 5
posicion = buscar_valor(matriz, valor_buscado)

# Mostrar resultado
print("Matriz:")
for fila in matriz:
    print(fila)

if posicion:
    print(f"\n✅ El valor {valor_buscado} se encontró en la posición {posicion}.")
else:
    print(f"\n❌ El valor {valor_buscado} NO se encontró en la matriz.")
