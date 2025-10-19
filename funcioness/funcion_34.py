def suma_cuadrados():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print(sum(x*x for x in Fabian))

if __name__ == "__main__":
    suma_cuadrados()