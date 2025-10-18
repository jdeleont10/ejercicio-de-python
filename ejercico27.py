
def sumas_matriz(mat):
    sum_filas = [sum(fila) for fila in mat]
    total = sum(sum_filas)
    return sum_filas, total

if __name__ == "__main__":
    n = int(input("Filas N: "))
    m = int(input("Columnas M: "))
    mat = []
    print("Ingresa la matriz fila por fila, números separados por espacio:")
    for i in range(n):
        fila = list(map(float, input(f"Fila {i+1}: ").split()))
        if len(fila) != m:
            raise ValueError("La cantidad de columnas no coincide.")
        mat.append(fila)
    sf, tot = sumas_matriz(mat)
    print("Suma por filas:", sf)
    print("Suma total:", tot)
