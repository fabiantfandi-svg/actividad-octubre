def contar_vocabulario():
    Torres = input('Ingresa un texto: ').lower().split()
    print(len(set(Torres)))

if __name__ == "__main__":
    contar_vocabulario()