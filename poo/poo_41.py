class Rectangulo2:
    def __init__(self, Fabian, David):
        self.Fabian = float(Fabian)
        self.David = float(David)
    def area(self):
        print(self.Fabian * self.David)
    def perimetro(self):
        print(2*(self.Fabian + self.David))

if __name__ == "__main__":
    Fabian = input("Base: ")
    David = input("Altura: ")
    r = Rectangulo2(Fabian, David)
    r.area()
    r.perimetro()