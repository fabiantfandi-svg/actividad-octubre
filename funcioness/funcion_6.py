def contar_vocales():
    Fabian = input('Ingresa un texto: ').lower()
    Fabian = sum(1 for c in Fabian if c in 'aeiouáéíóú')
    print(Fabian)

if __name__ == "__main__":
    contar_vocales()