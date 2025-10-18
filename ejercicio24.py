
def es_primo(n: int) -> bool:
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True

def primeros_10_primos():
    res = []
    x = 2
    while len(res) < 10:
        if es_primo(x): res.append(x)
        x += 1
    return res

if __name__ == "__main__":
    print(primeros_10_primos())
