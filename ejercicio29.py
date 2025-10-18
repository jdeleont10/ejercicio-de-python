
def suma_multiplos_3_o_5(n: int) -> int:
    return sum(x for x in range(n) if (x % 3 == 0) or (x % 5 == 0))

if __name__ == "__main__":
    n = int(input("n: "))
    print(suma_multiplos_3_o_5(n))
