
def es_bisiesto(anio: int) -> bool:
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)

if __name__ == "__main__":
    y = int(input("Año: "))
    print("bisiesto" if es_bisiesto(y) else "no bisiesto")
