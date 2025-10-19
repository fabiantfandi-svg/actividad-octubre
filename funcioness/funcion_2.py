def multiplicar_numeros():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    Fabian = 1
    for Fabian in Fabian:
        Fabian *= Fabian
    print(Fabian)

if __name__ == "__main__":
    multiplicar_numeros()