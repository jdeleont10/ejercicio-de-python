
def es_primo(n: int) -> bool:
    if n <= 1: return False
    if n <= 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True

def primos_1_a_50():
    return [i for i in range(1, 51) if es_primo(i)]

if __name__ == "__main__":
    print(primos_1_a_50())
