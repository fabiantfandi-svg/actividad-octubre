def lista_sin_duplicados():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    David = []
    for Fabian in Fabian:
        if Fabian not in David:
            David.append(Fabian)
    print(David)

if __name__ == "__main__":
    lista_sin_duplicados()