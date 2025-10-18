
def ordenar_sin_duplicados(lst):
    return sorted(set(lst))

if __name__ == "__main__":
    print("Ingresa números; ENTER vacío para terminar.")
    datos = []
    while True:
        s = input("n: ").strip()
        if s == "":
            break
        datos.append(float(s))
    print(ordenar_sin_duplicados(datos))
