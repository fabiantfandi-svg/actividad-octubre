def eliminar_elemento():
    Torres = input('Ingresa elementos separados por espacios: ').split()
    Fabian = input('Ingresa elemento a eliminar: ')
    while Fabian in Torres:
        Torres.remove(Fabian)
    print(Torres)

if __name__ == "__main__":
    eliminar_elemento()