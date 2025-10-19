def invertir_lista():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    David = list(reversed(Fabian))
    print(David)

if __name__ == "__main__":
    invertir_lista()