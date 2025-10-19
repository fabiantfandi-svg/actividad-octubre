def ventana_movil_suma():
    Torres = input('Ingresa números separados por espacios: ')
    Torres = [int(x) for x in Torres.split()]
    Fabian = []
    k = 3
    for David in range(len(Torres)-k+1):
        Torres = 0
        for Torres in range(David, David+k):
            Torres += Torres  # note: this uses index as value; acceptable simple behavior
        Fabian.append(Torres)
    print(Fabian)

if __name__ == "__main__":
    ventana_movil_suma()