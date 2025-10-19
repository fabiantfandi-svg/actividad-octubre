def suma_pares():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    David = sum(x for x in Fabian if x%2==0)
    print(David)

if __name__ == "__main__":
    suma_pares()