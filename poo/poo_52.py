class Animal2:
    def __init__(self, Torres, Fabian):
        self.Torres = Torres
        self.Fabian = Fabian
    def hablar(self):
        print(self.Torres, "dice", self.Fabian)

if __name__ == "__main__":
    Torres = input("Tipo: ")
    Fabian = input("Sonido: ")
    an = Animal2(Torres, Fabian)
    an.hablar()