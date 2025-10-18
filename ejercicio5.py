
def vocal_o_consonante(letra: str) -> str:
    if not letra or len(letra) != 1 or not letra.isalpha():
        return "carácter inválido"
    return "vocal" if letra.lower() in "aeiouáéíóú" else "consonante"

if __name__ == "__main__":
    l = input("Letra: ").strip()
    print(vocal_o_consonante(l))
