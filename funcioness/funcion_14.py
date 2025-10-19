def contar_ocurrencias():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    Fabian = {}
    for Fabian in Fabian:
        Fabian[Fabian] = Fabian.get(Fabian, 0) + 1
    print(Fabian)

if __name__ == "__main__":
    contar_ocurrencias()