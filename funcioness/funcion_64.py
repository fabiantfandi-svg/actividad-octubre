def filtrar_por_prefijo():
    Torres = input('Ingresa palabras separadas por espacios: ').split()
    Fabian = input('Ingresa prefijo: ')
    print([x for x in Torres if x.startswith(Fabian)])

if __name__ == "__main__":
    filtrar_por_prefijo()