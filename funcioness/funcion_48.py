def dividir_lista_en_pares():
    Torres = input('Ingresa números separados por espacios: ')
    Torres = [int(x) for x in Torres.split()]
    Fabian = [x for x in Torres if x%2==0]
    David = [x for x in Torres if x%2!=0]
    print(Fabian, David)

if __name__ == "__main__":
    dividir_lista_en_pares()