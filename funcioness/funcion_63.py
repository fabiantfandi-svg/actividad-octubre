def contar_mayusculas():
    Fabian = input('Ingresa un texto: ')
    print(sum(1 for c in Fabian if c.isupper()))

if __name__ == "__main__":
    contar_mayusculas()