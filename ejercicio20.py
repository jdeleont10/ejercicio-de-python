
def serie_triangulares(n_terminos: int):
    res = []
    acum = 0
    for i in range(1, n_terminos + 1):
        acum += i
        res.append(acum)
    return res

if __name__ == "__main__":
    t = int(input("Número de términos: "))
    print(serie_triangulares(t))
