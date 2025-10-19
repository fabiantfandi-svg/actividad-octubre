def ultimo_elemento():
    Torres = input('Ingresa elementos separados por espacios: ').split()
    print(Torres[-1] if Torres else '')

if __name__ == "__main__":
    ultimo_elemento()