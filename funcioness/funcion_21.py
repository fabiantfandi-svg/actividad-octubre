def mayor_valor():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print(max(Fabian) if Fabian else None)

if __name__ == "__main__":
    mayor_valor()