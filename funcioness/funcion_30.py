def filtrar_positivos():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print([x for x in Fabian if x>0])

if __name__ == "__main__":
    filtrar_positivos()