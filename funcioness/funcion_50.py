def contar_palabra_en_texto():
    Fabian = input('Ingresa un texto: ').lower()
    Fabian = input('Ingresa la palabra a buscar: ').lower()
    print(Fabian.split().count(Fabian))

if __name__ == "__main__":
    contar_palabra_en_texto()