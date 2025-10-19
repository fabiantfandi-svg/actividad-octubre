def contar_letras():
    Fabian = input('Ingresa un texto: ')
    David = {}
    for Fabian in Fabian:
        David[Fabian] = David.get(Fabian,0) + 1
    print(David)

if __name__ == "__main__":
    contar_letras()