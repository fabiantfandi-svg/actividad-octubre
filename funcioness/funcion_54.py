def invertir_palabras():
    Fabian = input('Ingresa una frase: ').split()
    print(' '.join(reversed(Fabian)))

if __name__ == "__main__":
    invertir_palabras()