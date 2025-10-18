
def multiplo_5_y_7(n: int) -> bool:
    return n % 5 == 0 and n % 7 == 0

if __name__ == "__main__":
    n = int(input("Entero: "))
    print("sí" if multiplo_5_y_7(n) else "no")
