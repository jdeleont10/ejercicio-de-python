
def pares_hasta_n(n: int):
    return [x for x in range(2, n+1, 2)]

if __name__ == "__main__":
    n = int(input("n: "))
    print(pares_hasta_n(n))
