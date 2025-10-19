def contar_vocales_palabra():
    Fabian = input('Ingresa una palabra: ').lower()
    print(sum(1 for c in Fabian if c in 'aeiouáéíóú'))

if __name__ == "__main__":
    contar_vocales_palabra()