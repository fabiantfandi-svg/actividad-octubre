def es_palindromo():
    Fabian = input('Ingresa un texto: ').replace(' ', '').lower()
    print(Fabian == Fabian[::-1])

if __name__ == "__main__":
    es_palindromo()