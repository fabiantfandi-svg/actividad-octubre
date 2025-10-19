def convertir_enteros():
    Fabian = input('Ingresa valores separados por espacios: ').split()
    print([int(x) for x in Fabian])

if __name__ == "__main__":
    convertir_enteros()