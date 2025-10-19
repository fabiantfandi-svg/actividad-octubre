def interseccion_listas():
    Fabian = input('Ingresa primeros elementos: ').split()
    Fabian = input('Ingresa segundos elementos: ').split()
    print([x for x in Fabian if x in Fabian])

if __name__ == "__main__":
    interseccion_listas()