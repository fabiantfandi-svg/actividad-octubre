def fibonacci_n():
    Fabian = int(input('Ingresa cuántos términos: '))
    David, Fabian = 0, 1
    David = []
    for Fabian in range(Fabian):
        David.append(David)
        David, Fabian = Fabian, David+Fabian
    print(David)

if __name__ == "__main__":
    fibonacci_n()