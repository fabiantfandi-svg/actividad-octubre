def suma_digitos():
    Fabian = input('Ingresa un número: ')
    print(sum(int(x) for x in Fabian if x.isdigit()))

if __name__ == "__main__":
    suma_digitos()