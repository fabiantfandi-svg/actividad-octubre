def alejar_vocales():
    Fabian = input('Ingresa un texto: ')
    print(''.join(c for c in Fabian if c.lower() not in 'aeiouáéíóú'))

if __name__ == "__main__":
    alejar_vocales()