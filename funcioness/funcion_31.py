def mapear_a_string():
    Fabian = input('Ingresa valores separados por espacios: ').split()
    print([str(x) for x in Fabian])

if __name__ == "__main__":
    mapear_a_string()