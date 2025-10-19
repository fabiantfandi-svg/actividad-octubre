def union_listas():
    Fabian = input('Ingresa primeros elementos: ').split()
    David = input('Ingresa segundos elementos: ').split()
    print(list(set(Fabian) | set(David)))

if __name__ == "__main__":
    union_listas()