def concat_tuplas():
    Fabian = tuple(input('Ingresa elementos de la primera tupla separados por espacios: ').split())
    David = tuple(input('Ingresa elementos de la segunda tupla separados por espacios: ').split())
    print(Fabian + David)

if __name__ == "__main__":
    concat_tuplas()