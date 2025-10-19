def sumar_numeros_100():
    Torres = input('Ingresa números separados por espacios: ')
    Torres = [int(x) for x in Torres.split()]
    print(sum(Torres))

if __name__ == "__main__":
    sumar_numeros_100()