
def es_palindromo(cadena: str) -> bool:
    normal = ''.join(ch.lower() for ch in cadena if ch.isalnum())
    return normal == normal[::-1]

if __name__ == "__main__":
    s = input("Cadena: ")
    print("palíndromo" if es_palindromo(s) else "no palíndromo")
