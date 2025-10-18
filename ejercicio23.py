
def divisores_de(n: int):
    if n == 0: return []
    divisores = set()
    i = 1
    while i * i <= n:
        if n % i == 0:
            divisores.add(i)
            divisores.add(n // i)
        i += 1
    return sorted(divisores)

if __name__ == "__main__":
    n = int(input("n: "))
    print(divisores_de(n))
