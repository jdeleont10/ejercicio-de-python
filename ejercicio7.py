
def anio_nacimiento_valido(anio: int, anio_actual: int) -> bool:
    return anio > 1900 and anio < anio_actual

if __name__ == "__main__":
    y = int(input("Año de nacimiento: "))
    act = int(input("Año actual: "))
    print("válido" if anio_nacimiento_valido(y, act) else "inválido")
