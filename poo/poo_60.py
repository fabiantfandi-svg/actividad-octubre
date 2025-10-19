class Rectangulo3:
    def __init__(self, Torres, Fabian):
        self.Torres = float(Torres)
        self.Fabian = float(Fabian)
    def area(self):
        print(self.Torres * self.Fabian)
    def perimetro(self):
        print(2*(self.Torres + self.Fabian))

if __name__ == "__main__":
    Torres = input("Base: ")
    Fabian = input("Altura: ")
    r = Rectangulo3(Torres, Fabian)
    r.area()
    r.perimetro()