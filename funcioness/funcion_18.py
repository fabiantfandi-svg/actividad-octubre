def ordenar_numeros():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    Fabian = sorted(Fabian)
    print(Fabian)

if __name__ == "__main__":
    ordenar_numeros()