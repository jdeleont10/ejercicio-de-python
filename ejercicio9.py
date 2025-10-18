
def calificacion_letra(puntaje: float) -> str:
    if puntaje < 0 or puntaje > 100: return "puntaje inválido"
    if 90 <= puntaje <= 100: return "A"
    if 80 <= puntaje <= 89: return "B"
    if 70 <= puntaje <= 79: return "C"
    if 60 <= puntaje <= 69: return "D"
    return "F"

if __name__ == "__main__":
    p = float(input("Puntaje [0..100]: "))
    print(calificacion_letra(p))
