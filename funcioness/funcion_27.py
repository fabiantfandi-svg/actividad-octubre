def primer_elemento():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    print(Fabian[0] if Fabian else '')

if __name__ == "__main__":
    primer_elemento()