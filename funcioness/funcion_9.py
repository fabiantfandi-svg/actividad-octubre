def max_y_min():
    Fabian = input('Ingresa números separados por espacios: ')
    Fabian = [int(x) for x in Fabian.split()]
    print(max(Fabian), min(Fabian))

if __name__ == "__main__":
    max_y_min()