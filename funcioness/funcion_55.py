def filtrar_longitud():
    Fabian = input('Ingresa palabras separadas por espacios: ').split()
    David = int(input('Longitud mínima: '))
    print([x for x in Fabian if len(x) >= David])

if __name__ == "__main__":
    filtrar_longitud()