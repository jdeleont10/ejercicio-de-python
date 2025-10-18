
def media_serie(numeros):
    if not numeros: raise ValueError("La lista está vacía")
    return sum(numeros)/len(numeros)

if __name__ == "__main__":
    print("Ingresa números; ENTER vacío para terminar.")
    datos = []
    while True:
        s = input("n: ").strip()
        if s == "": break
        datos.append(float(s))
    print(media_serie(datos))
