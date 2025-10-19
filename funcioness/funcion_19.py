def ordenar_numeros_desc():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    David = sorted(Fabian, reverse=True)
    print(David)

if __name__ == "__main__":
    ordenar_numeros_desc()