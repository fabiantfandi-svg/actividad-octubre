def duplicar_lista():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print([x*2 for x in Fabian])

if __name__ == "__main__":
    duplicar_lista()