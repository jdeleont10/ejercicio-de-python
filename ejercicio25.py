
def es_perfecto(n: int) -> bool:
    if n <= 1:
        return False
    suma = 1
    i = 2
    while i * i <= n:
        if n % i == 0:
            suma += i
            j = n // i
            if j != i:
                suma += j
        i += 1
    return suma == n

if __name__ == "__main__":
    n = int(input("Entero (>1): "))
    print("perfecto" if es_perfecto(n) else "no perfecto")
