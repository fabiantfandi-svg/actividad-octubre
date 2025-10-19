def primero_unico():
    Fabian = input('Ingresa elementos separados por espacios: ').split()
    for Fabian in Fabian:
        if Fabian.count(Fabian) == 1:
            print(Fabian)
            break
    else:
        print('')

if __name__ == "__main__":
    primero_unico()