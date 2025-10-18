
def numeros_hasta_cero(flujo):
    res = []
    for x in flujo:
        if x == 0: break
        res.append(x)
    return res

if __name__ == "__main__":
    print("Ingresa números; 0 para terminar.")
    datos = []
    while True:
        x = float(input("n: "))
        if x == 0: break
        datos.append(x)
    print(numeros_hasta_cero(datos))
