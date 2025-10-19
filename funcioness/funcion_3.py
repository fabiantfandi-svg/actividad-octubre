def promedio():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [float(x) for x in Fabian.split()]
    print(sum(Fabian)/len(Fabian) if Fabian else 0)

if __name__ == "__main__":
    promedio()