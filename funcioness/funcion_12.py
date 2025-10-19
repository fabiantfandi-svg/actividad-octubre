def es_primo():
    Torres = int(input('Ingresa un entero: '))
    if Torres < 2:
        print(False)
    else:
        Fabian = True
        for David in range(2, int(Torres**0.5)+1):
            if Torres % David == 0:
                Fabian = False
                break
        print(Fabian)

if __name__ == "__main__":
    es_primo()