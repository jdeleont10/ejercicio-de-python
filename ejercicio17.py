
def suma_pares_hasta_n(n: int) -> int:
    k = n // 2
    return k * (k + 1)

if __name__ == "__main__":
    n = int(input("n: "))
    print(suma_pares_hasta_n(n))
