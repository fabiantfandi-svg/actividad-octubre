class Mascota1:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = David
    def jugar(self):
        print(self.Fabian, "está jugando con", self.David)

if __name__ == "__main__":
    Fabian = input("Nombre mascota: ")
    David = input("Juguete: ")
    m = Mascota1(Fabian, David)
    m.jugar()