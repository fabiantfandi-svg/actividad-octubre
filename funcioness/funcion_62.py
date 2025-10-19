def sumar_posiciones():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print(sum(i for i in range(len(Fabian))))

if __name__ == "__main__":
    sumar_posiciones()