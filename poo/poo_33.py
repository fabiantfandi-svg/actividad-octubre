class Animal1:
    def __init__(self, Fabian, David):
        self.Fabian = Fabian
        self.David = David
    def hablar(self):
        print(self.Fabian, "dice", self.David)

if __name__ == "__main__":
    Fabian = input("Tipo: ")
    David = input("Sonido: ")
    an = Animal1(Fabian, David)
    an.hablar()