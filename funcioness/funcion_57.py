def rot13_simple():
    Fabian = input('Ingresa un texto: ')
    trans = str.maketrans('abcdefghijklmnopqrstuvwxyz','nopqrstuvwxyzabcdefghijklm')
    print(Fabian.lower().translate(trans))

if __name__ == "__main__":
    rot13_simple()