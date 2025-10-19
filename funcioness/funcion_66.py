def es_subconjunto():
    Fabian = set(input('Ingresa primeros elementos: ').split())
    Fabian = set(input('Ingresa segundos elementos: ').split())
    print(Fabian.issubset(Fabian))

if __name__ == "__main__":
    es_subconjunto()