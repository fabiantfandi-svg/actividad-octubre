def convertir_a_mayusculas_lista():
    Torres = input('Ingresa palabras separadas por espacios: ').split()
    print([x.upper() for x in Torres])

if __name__ == "__main__":
    convertir_a_mayusculas_lista()