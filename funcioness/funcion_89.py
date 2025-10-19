def sumar_numeros_89():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print(sum(Fabian))

if __name__ == "__main__":
    sumar_numeros_89()