def es_anagrama():
    Torres = ''.join(sorted(input('Ingresa la primera palabra: ').replace(' ', '').lower()))
    Fabian = ''.join(sorted(input('Ingresa la segunda palabra: ').replace(' ', '').lower()))
    print(Torres == Fabian)

if __name__ == "__main__":
    es_anagrama()