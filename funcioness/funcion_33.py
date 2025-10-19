def join_con_guion():
    Fabian = input('Ingresa valores separados por espacios: ').split()
    print('-'.join([str(x) for x in Fabian]))

if __name__ == "__main__":
    join_con_guion()