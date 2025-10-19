def suma_impares():
    Torres = input('Ingresa números separados por espacios: ')
    Torres = [int(x) for x in Torres.split()]
    Fabian = sum(x for x in Torres if x%2!=0)
    print(Fabian)

if __name__ == "__main__":
    suma_impares()