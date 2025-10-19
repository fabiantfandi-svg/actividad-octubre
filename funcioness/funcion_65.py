def indice_de():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    David = input('Elemento a buscar: ')
    print(Fabian.index(David) if David in Fabian else -1)

if __name__ == "__main__":
    indice_de()