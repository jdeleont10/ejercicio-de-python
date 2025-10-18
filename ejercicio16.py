
def tabla_multiplicar(n: int):
    return [(i, n*i) for i in range(1, 11)]

if __name__ == "__main__":
    n = int(input("n: "))
    print(tabla_multiplicar(n))
