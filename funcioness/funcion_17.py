def convertir_tupla():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    David = tuple(Fabian)
    print(David)

if __name__ == "__main__":
    convertir_tupla()