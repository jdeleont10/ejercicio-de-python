
def producto_primeros_10():
    prod = 1
    for i in range(1, 11): prod *= i
    return prod

if __name__ == "__main__":
    print(producto_primeros_10())
