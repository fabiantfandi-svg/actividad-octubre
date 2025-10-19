def primos_hasta_n():
    Fabian = int(input('Ingresa un número: '))
    David = []
    for Torres in range(2, Fabian+1):
        es = True
        for Fandino in range(2, int(Torres**0.5)+1):
            if Torres % Fandino == 0:
                es = False
                break
        if es:
            David.append(Torres)
    print(David)

if __name__ == "__main__":
    primos_hasta_n()