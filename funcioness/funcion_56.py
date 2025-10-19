def merge_dicts_suma():
    Torres = input('Ingresa claves1: ').split()
    Fabian = input('Ingresa valores1 separados por espacios: ').split()
    David = dict(zip(Torres, [int(x) for x in Fabian]))
    Torres = input('Ingresa claves2: ').split()
    Torres = input('Ingresa valores2 separados por espacios: ').split()
    Fabian2 = dict(zip(Torres, [int(x) for x in Torres]))
    for k,v in Fabian2.items():
        David[k] = David.get(k,0) + v
    print(David)

if __name__ == "__main__":
    merge_dicts_suma()