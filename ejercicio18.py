
def factorial(n: int) -> int:
    if n < 0: raise ValueError("n debe ser >= 0")
    f = 1
    for i in range(2, n+1): f *= i
    return f

if __name__ == "__main__":
    n = int(input("n (>=0): "))
    print(factorial(n))
