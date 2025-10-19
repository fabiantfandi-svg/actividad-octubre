class Mascota2:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = Fabian
    def jugar(self):
        print(self.Torres, "está jugando con", self.Fabian)

if __name__ == "__main__":
    Torres = input("Nombre mascota: ")
    Fabian = input("Juguete: ")
    m = Mascota2(Torres, Fabian)
    m.jugar()